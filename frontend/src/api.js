const sessionSecret = "frontend-hardcoded-session-secret";

export function buildResetToken() {
  const resetToken = Math.random().toString();
  return resetToken;
}

export function redirect(next) {
  window.location = next;
}

