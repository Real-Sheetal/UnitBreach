import { UnitBreachApi, ApiError } from "./api.js";

const TOTAL_DOORS = 100;
const DOORS_PER_UNIT = 20;
const DOOR_TIMER_SECONDS = 480; // 8 minutes per door

const els = {
  subjectSelect: document.getElementById("subjectSelect"),
  userIdInput: document.getElementById("userIdInput"),
  syncProgressBtn: document.getElementById("syncProgressBtn"),
  unitBadge: document.getElementById("unitBadge"),
  doorBadge: document.getElementById("doorBadge"),
  doorStateBadge: document.getElementById("doorStateBadge"),
  doorTitle: document.getElementById("doorTitle"),
  timerDisplay: document.getElementById("timerDisplay"),
  resetTimerBtn: document.getElementById("resetTimerBtn"),
  progressText: document.getElementById("progressText"),
  progressBar: document.getElementById("progressBar"),
  progressTrack: document.querySelector(".progress-track"),
  doorClue: document.getElementById("doorClue"),
  doorQuestion: document.getElementById("doorQuestion"),
  answerForm: document.getElementById("answerForm"),
  answerInput: document.getElementById("answerInput"),
  submitBtn: document.getElementById("submitBtn"),
  prevDoorBtn: document.getElementById("prevDoorBtn"),
  nextDoorBtn: document.getElementById("nextDoorBtn"),
  feedbackBox: document.getElementById("feedbackBox"),
  feedbackStatus: document.getElementById("feedbackStatus"),
  feedbackScore: document.getElementById("feedbackScore"),
  feedbackMessage: document.getElementById("feedbackMessage"),
  unitTabs: document.getElementById("unitTabs"),
  doorGrid: document.getElementById("doorGrid"),
};

const state = {
  subject: "eee",
  doorNumber: 1,
  activeUnitTab: 1,
  unlockedDoors: new Set(),
  timeRemaining: DOOR_TIMER_SECONDS,
  timerIntervalId: null,
  submitting: false,
};

function storageKey() {
  const uid = getUserId() || "guest";
  return `unitbreach:${uid}:${state.subject}:unlocked`;
}

function getUserId() {
  const raw = Number(els.userIdInput?.value);
  return Number.isInteger(raw) && raw > 0 ? raw : null;
}

function loadLocalUnlocked() {
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey()) || "[]");
    state.unlockedDoors = new Set(Array.isArray(saved) ? saved : []);
  } catch {
    state.unlockedDoors = new Set();
  }
}

function saveLocalUnlocked() {
  try {
    localStorage.setItem(storageKey(), JSON.stringify([...state.unlockedDoors]));
  } catch {
    // Ignore storage quota/privacy errors
  }
}

function getUnitForDoor(doorNumber) {
  return Math.floor((doorNumber - 1) / DOORS_PER_UNIT) + 1;
}

function formatTime(seconds) {
  const clamped = Math.max(0, Number(seconds) || 0);
  const mins = String(Math.floor(clamped / 60)).padStart(2, "0");
  const secs = String(clamped % 60).padStart(2, "0");
  return `${mins}:${secs}`;
}

function renderTimer() {
  els.timerDisplay.textContent = formatTime(state.timeRemaining);
  els.timerDisplay.classList.toggle("is-warning", state.timeRemaining <= 120 && state.timeRemaining > 30);
  els.timerDisplay.classList.toggle("is-danger", state.timeRemaining <= 30);
}

function stopTimer() {
  if (state.timerIntervalId !== null) {
    window.clearInterval(state.timerIntervalId);
    state.timerIntervalId = null;
  }
}

function startTimer(seconds = DOOR_TIMER_SECONDS) {
  stopTimer();
  state.timeRemaining = seconds;
  renderTimer();

  state.timerIntervalId = window.setInterval(() => {
    state.timeRemaining -= 1;
    renderTimer();

    if (state.timeRemaining <= 0) {
      stopTimer();
      showFeedback(
        false,
        0,
        "Time expired! The 8-minute lock reset for this door. Click Reset 8m or try again."
      );
    }
  }, 1000);
}

function showFeedback(unlocked, score, message) {
  els.feedbackBox.hidden = false;
  els.feedbackBox.classList.toggle("is-unlocked", Boolean(unlocked));
  els.feedbackBox.classList.toggle("is-locked", !unlocked);
  els.feedbackStatus.textContent = unlocked ? "DOOR UNLOCKED" : "LOCK HELD";
  els.feedbackScore.textContent = `Score: ${Number(score || 0).toFixed(2)}`;
  els.feedbackMessage.textContent = message;
}

function hideFeedback() {
  els.feedbackBox.hidden = true;
}

function renderProgress() {
  const count = state.unlockedDoors.size;
  els.progressText.textContent = `${count} / ${TOTAL_DOORS} Doors Unlocked`;
  els.progressBar.style.width = `${count}%`;
  if (els.progressTrack) {
    els.progressTrack.setAttribute("aria-valuenow", String(count));
  }
}

function renderUnitTabs() {
  const tabs = els.unitTabs.querySelectorAll(".unit-tab");
  tabs.forEach((tab) => {
    const unit = Number(tab.dataset.unit);
    tab.classList.toggle("is-active", unit === state.activeUnitTab);
  });
}

function renderDoorGrid() {
  const start = (state.activeUnitTab - 1) * DOORS_PER_UNIT + 1;
  const end = start + DOORS_PER_UNIT - 1;
  const fragment = document.createDocumentFragment();

  for (let door = start; door <= end; door += 1) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "door-tile";
    btn.textContent = String(door);
    btn.dataset.door = String(door);

    if (door === state.doorNumber) btn.classList.add("is-current");
    if (state.unlockedDoors.has(door)) btn.classList.add("is-unlocked");

    btn.addEventListener("click", () => loadDoor(door, { resetTimer: true }));
    fragment.appendChild(btn);
  }

  els.doorGrid.replaceChildren(fragment);
}

function updateDoorStateBadge() {
  const isUnlocked = state.unlockedDoors.has(state.doorNumber);
  els.doorStateBadge.textContent = isUnlocked ? "UNLOCKED" : "LOCKED";
  els.doorStateBadge.classList.toggle("badge-unlocked", isUnlocked);
  els.doorStateBadge.classList.toggle("badge-locked", !isUnlocked);
}

async function loadDoor(doorNumber, { resetTimer = false } = {}) {
  const clamped = Math.max(1, Math.min(TOTAL_DOORS, Number(doorNumber) || 1));
  state.doorNumber = clamped;
  state.activeUnitTab = getUnitForDoor(clamped);

  renderUnitTabs();
  renderDoorGrid();
  updateDoorStateBadge();
  hideFeedback();

  els.unitBadge.textContent = `UNIT ${state.activeUnitTab} / 5`;
  els.doorBadge.textContent = `DOOR ${clamped} / ${TOTAL_DOORS}`;
  els.doorTitle.textContent = "Loading Lock...";
  els.doorClue.textContent = "Fetching syllabus cipher...";
  els.doorQuestion.textContent = "Waiting for door payload...";

  els.prevDoorBtn.disabled = clamped <= 1;
  els.nextDoorBtn.disabled = clamped >= TOTAL_DOORS;

  try {
    const payload = await UnitBreachApi.getDoor(state.subject, clamped);
    const door = payload.door || {};
    els.doorTitle.textContent = door.title || `${state.subject.toUpperCase()} Door ${clamped}`;
    els.doorClue.textContent = door.clue || "No clue provided.";
    els.doorQuestion.textContent = door.question || "No question provided.";

    const timerSec = Number(payload.timer_seconds) || DOOR_TIMER_SECONDS;
    if (resetTimer || state.timerIntervalId === null) {
      startTimer(timerSec);
    }
  } catch (err) {
    const msg = err instanceof ApiError ? err.message : "Failed to load door.";
    els.doorTitle.textContent = `Door ${clamped} (Offline Preview)`;
    els.doorClue.textContent = "Backend unreachable — check Flask server or CORS settings.";
    els.doorQuestion.textContent = msg;
    if (resetTimer || state.timerIntervalId === null) {
      startTimer(DOOR_TIMER_SECONDS);
    }
  }
}

async function syncProgressFromServer() {
  const userId = getUserId();
  loadLocalUnlocked();
  renderProgress();
  renderDoorGrid();

  if (!userId) {
    showFeedback(false, 0, "Enter a numeric Player ID to sync progress from MySQL, or keep playing as Guest.");
    return;
  }

  try {
    const data = await UnitBreachApi.getProgress(userId, state.subject);
    const unlockedCount = Math.max(0, Math.min(TOTAL_DOORS, Number(data.unlocked_doors) || 0));
    for (let d = 1; d <= unlockedCount; d += 1) {
      state.unlockedDoors.add(d);
    }
    saveLocalUnlocked();
    renderProgress();
    renderDoorGrid();
    updateDoorStateBadge();

    const nextDoor = Math.max(1, Math.min(TOTAL_DOORS, Number(data.next_door) || 1));
    await loadDoor(nextDoor, { resetTimer: true });
    showFeedback(true, 1, `Synced ${unlockedCount} unlocked doors for Player #${userId}.`);
  } catch (err) {
    const msg = err instanceof ApiError ? err.message : "Could not sync progress.";
    showFeedback(false, 0, msg);
  }
}

async function handleSubmit(event) {
  event.preventDefault();
  if (state.submitting) return;

  const answer = els.answerInput.value.trim();
  if (!answer) {
    showFeedback(false, 0, "Type an answer before attempting to breach the door.");
    return;
  }

  state.submitting = true;
  els.submitBtn.disabled = true;
  els.submitBtn.textContent = "Evaluating...";

  try {
    const result = await UnitBreachApi.submitAnswer(state.subject, state.doorNumber, {
      answer,
      timeRemaining: Math.max(0, state.timeRemaining),
      userId: getUserId(),
    });

    if (result.unlocked) {
      state.unlockedDoors.add(state.doorNumber);
      saveLocalUnlocked();
      renderProgress();
      renderDoorGrid();
      updateDoorStateBadge();
      showFeedback(true, result.score, result.feedback || "Door unlocked!");

      if (result.completed_game) {
        stopTimer();
        showFeedback(true, result.score, "All 100 doors breached! Subject complete.");
      } else if (result.next_door && result.next_door !== state.doorNumber) {
        window.setTimeout(() => {
          els.answerInput.value = "";
          loadDoor(result.next_door, { resetTimer: true });
        }, 1200);
      }
    } else if (result.reason === "timeout") {
      startTimer(Number(result.timer_seconds) || DOOR_TIMER_SECONDS);
      showFeedback(false, 0, result.feedback || "Timer expired. Lock reset.");
    } else {
      showFeedback(false, result.score, result.feedback || "Answer did not unlock this door.");
    }
  } catch (err) {
    const msg = err instanceof ApiError ? err.message : "Submission failed.";
    showFeedback(false, 0, msg);
  } finally {
    state.submitting = false;
    els.submitBtn.disabled = false;
    els.submitBtn.textContent = "Attempt Breach";
  }
}

function bindEvents() {
  els.subjectSelect.addEventListener("change", () => {
    state.subject = els.subjectSelect.value;
    loadLocalUnlocked();
    renderProgress();
    loadDoor(1, { resetTimer: true });
  });

  els.syncProgressBtn.addEventListener("click", syncProgressFromServer);

  els.resetTimerBtn.addEventListener("click", () => {
    startTimer(DOOR_TIMER_SECONDS);
    hideFeedback();
  });

  els.prevDoorBtn.addEventListener("click", () => {
    if (state.doorNumber > 1) loadDoor(state.doorNumber - 1, { resetTimer: true });
  });

  els.nextDoorBtn.addEventListener("click", () => {
    if (state.doorNumber < TOTAL_DOORS) loadDoor(state.doorNumber + 1, { resetTimer: true });
  });

  els.unitTabs.addEventListener("click", (event) => {
    const tab = event.target.closest(".unit-tab");
    if (!tab) return;
    state.activeUnitTab = Number(tab.dataset.unit) || 1;
    renderUnitTabs();
    renderDoorGrid();
  });

  els.answerForm.addEventListener("submit", handleSubmit);
}

bindEvents();
loadLocalUnlocked();
renderProgress();
loadDoor(1, { resetTimer: true });