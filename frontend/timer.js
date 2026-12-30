export const DEFAULT_DOOR_SECONDS = 480; // 8 minutes per door

export function formatTime(seconds) {
  const clamped = Math.max(0, Math.floor(Number(seconds) || 0));
  const mins = String(Math.floor(clamped / 60)).padStart(2, "0");
  const secs = String(clamped % 60).padStart(2, "0");
  return `${mins}:${secs}`;
}

export class DoorTimer {
  /**
   * @param {Object} options
   * @param {number} [options.durationSeconds=480]
   * @param {(remaining: number, formatted: string) => void} [options.onTick]
   * @param {() => void} [options.onTimeout]
   * @param {number} [options.warningThreshold=120]
   * @param {number} [options.dangerThreshold=30]
   */
  constructor({
    durationSeconds = DEFAULT_DOOR_SECONDS,
    onTick = () => {},
    onTimeout = () => {},
    warningThreshold = 120,
    dangerThreshold = 30,
  } = {}) {
    this.durationSeconds = durationSeconds;
    this.remaining = durationSeconds;
    this.onTick = onTick;
    this.onTimeout = onTimeout;
    this.warningThreshold = warningThreshold;
    this.dangerThreshold = dangerThreshold;
    this.intervalId = null;
  }

  getRemaining() {
    return this.remaining;
  }

  getState() {
    if (this.remaining <= this.dangerThreshold) return "danger";
    if (this.remaining <= this.warningThreshold) return "warning";
    return "normal";
  }

  start(seconds = this.durationSeconds) {
    this.stop();
    this.remaining = Math.max(0, Math.floor(Number(seconds) || this.durationSeconds));
    this.onTick(this.remaining, formatTime(this.remaining));

    this.intervalId = window.setInterval(() => {
      this.remaining -= 1;
      this.onTick(this.remaining, formatTime(this.remaining));

      if (this.remaining <= 0) {
        this.stop();
        this.onTimeout();
      }
    }, 1000);
  }

  stop() {
    if (this.intervalId !== null) {
      window.clearInterval(this.intervalId);
      this.intervalId = null;
    }
  }

  reset(seconds = this.durationSeconds) {
    this.start(seconds);
  }

  /**
   * Convenience helper to update a DOM timer element directly.
   * @param {HTMLElement | null} element
   */
  renderTo(element) {
    if (!element) return;
    element.textContent = formatTime(this.remaining);
    element.classList.toggle("is-warning", this.getState() === "warning");
    element.classList.toggle("is-danger", this.getState() === "danger");
  }
}