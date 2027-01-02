import http from 'k6/http';
import { check, sleep } from 'k6';
import { config } from './config.js';
import { metrics } from './metrics.js';

function thinkTime(minSeconds, maxSeconds) {
  sleep(minSeconds + Math.random() * (maxSeconds - minSeconds));
}

function jsonPath(response, path) {
  if (response.status !== 200 || !response.body) {
    return undefined;
  }

  try {
    return response.json(path);
  } catch (error) {
    if (error instanceof SyntaxError) {
      return undefined;
    }
    throw error;
  }
}

function hasPizzaName(response) {
  return jsonPath(response, 'pizza.name') !== undefined;
}

// Sem avaliações o QuickPizza pode devolver "ratings": null; o campo ausente é que reprova
function hasRatingsList(response) {
  const ratings = jsonPath(response, 'ratings');
  return ratings === null || Array.isArray(ratings);
}

const authHeaders = {
  headers: { 'Content-Type': 'application/json', 'Authorization': config.authHeader },
};

export function userFlow() {
  const recommendationRes = http.post(
    `${config.baseUrl}/api/pizza`,
    JSON.stringify({
      maxCaloriesPerSlice: 1000,
      mustBeVegetarian: false,
      excludedIngredients: [],
      excludedTools: [],
      maxNumberOfToppings: 5,
      minNumberOfToppings: 2,
    }),
    authHeaders
  );
  metrics.recommendationDuration.add(recommendationRes.timings.duration);

  check(recommendationRes, {
    'POST /api/pizza status 200': (r) => r.status === 200,
    'POST /api/pizza retorna pizza': hasPizzaName,
  });

  thinkTime(1, 3);

  const ratingsRes = http.get(`${config.baseUrl}/api/ratings`, authHeaders);
  metrics.ratingsDuration.add(ratingsRes.timings.duration);

  check(ratingsRes, {
    'GET /api/ratings status 200': (r) => r.status === 200,
    'GET /api/ratings retorna lista': hasRatingsList,
  });

  thinkTime(1, 3);
}
