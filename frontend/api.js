const DEFAULT_API_BASE =
  window.UNITBREACH_API_BASE ||
  (window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1"
    ? "http://127.0.0.1:5000/api"
    : "/api");

class ApiError extends Error {
  constructor(message, status = 0, payload = null) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.payload = payload;
  }
}

async function requestJson(path, { method = "GET", body = null, timeoutMs = 25000 } = {}) {
  const controller = new AbortController();
  const timerId = window.setTimeout(() => controller.abort(), timeoutMs);

  const headers = { Accept: "application/json" };
  const options = { method, headers, signal: controller.signal };

  if (body !== null) {
    headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }

  try {
    const response = await fetch(`${DEFAULT_API_BASE}${path}`, options);
    let payload = null;
    try {
      payload = await response.json();
    } catch {
      payload = null;
    }

    if (!response.ok) {
      const message =
        (payload && (payload.error || payload.message)) ||
        `Request failed with status ${response.status}`;
      throw new ApiError(message, response.status, payload);
    }

    return payload;
  } catch (err) {
    if (err.name === "AbortError") {
      throw new ApiError("Request timed out while contacting the UnitBreach server.", 408);
    }
    if (err instanceof ApiError) {
      throw err;
    }
    throw new ApiError(err?.message || "Network error contacting backend.", 0);
  } finally {
    window.clearTimeout(timerId);
  }
}

function normalizeSubject(subject) {
  return String(subject || "").trim().toLowerCase();
}

export const UnitBreachApi = {
  baseUrl: DEFAULT_API_BASE,

  health() {
    return requestJson("/health", { timeoutMs: 6000 });
  },

  getSubjects() {
    return requestJson("/subjects", { timeoutMs: 8000 });
  },

  getDoor(subject, doorNumber) {
    const subj = normalizeSubject(subject);
    return requestJson(`/doors/${encodeURIComponent(subj)}/${Number(doorNumber)}`);
  },

  submitAnswer(subject, doorNumber, { answer, timeRemaining, userId = null }) {
    const subj = normalizeSubject(subject);
    return requestJson(`/doors/${encodeURIComponent(subj)}/${Number(doorNumber)}/submit`, {
      method: "POST",
      body: {
        answer,
        time_remaining: Number(timeRemaining),
        user_id: userId,
      },
    });
  },

  getProgress(userId, subject) {
    const subj = normalizeSubject(subject);
    return requestJson(`/progress/${Number(userId)}/${encodeURIComponent(subj)}`);
  },
};

export { ApiError };