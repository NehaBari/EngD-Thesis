const VISITOR_ID_KEY = "smart_waiter_visitor_id";
const EXPERIMENT_NAME = "menu_quantity_feedback_v1";

function getVisitorId() {
  let visitorId = localStorage.getItem(VISITOR_ID_KEY);

  if (!visitorId) {
    visitorId = crypto.randomUUID();
    localStorage.setItem(VISITOR_ID_KEY, visitorId);
  }

  return visitorId;
}

// Convert text into a stable numeric bucket.
function getBucket(text) {
  let hash = 2166136261;

  for (let index = 0; index < text.length; index += 1) {
    hash ^= text.charCodeAt(index);
    hash = Math.imul(hash, 16777619);
  }

  return (hash >>> 0) % 10000;
}

export function getMenuQuantityExperiment() {
  const visitorId = getVisitorId();

  // Stable 50/50 assignment.
  const bucket = getBucket(`${EXPERIMENT_NAME}:${visitorId}`);
  const variant = bucket < 5000 ? "A" : "B";

  return {
    visitorId,
    experimentName: EXPERIMENT_NAME,
    variant,
  };
}