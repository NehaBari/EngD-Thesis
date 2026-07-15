// Name used to store the assignment in the browser

const STORAGE_KEY = "order_creation_experiment_variant";
const VISITOR_ID_KEY = "smart_waiter_visitor_id";
const EXPERIMENT_NAME = "menu_quantity_feedback_v1";

/*
Return the customer's experiment variant.

The assignment is created only once and stored in localStorage,
so refreshing the page does not move the customer between A and B.
*/

export function getOrderCreationVariant(){
    // check whether this browser instant was assigned before

    const savedVariant = localStorage.getItem(STORAGE_KEY);

    if (savedVariant) {
        return savedVariant

    }

    // Assign approximately half of the 
    // visitors to each version

    const newVariant = Math.random() < 0.5 ? "A" : "B"; 

      // Keep the assignment stable for this browser.
    localStorage.setItem(STORAGE_KEY, newVariant);

    return newVariant;

}

function getVisitorId() {
  let visitorId = localStorage.getItem(VISITOR_ID_KEY);

  if (!visitorId) {
    visitorId = crypto.randomUUID();
    localStorage.setItem(VISITOR_ID_KEY, visitorId);
  }

  return visitorId;
}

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

  const bucket = getBucket(
    `${EXPERIMENT_NAME}:${visitorId}`
  );

  const variant = bucket < 5000 ? "A" : "B";

  return {
    visitorId,
    experimentName: EXPERIMENT_NAME,
    variant,
  };
}