import { camelCase, snakeCase } from "scule";

// 1. Convert keys from a snake_case API response to camelCase
const apiResponse = { user_id: 42, first_name: "Ada", last_login_at: "2026-11-28" };
const toCamel = (obj) =>
  Object.fromEntries(Object.entries(obj).map(([k, v]) => [camelCase(k), v]));
const user = toCamel(apiResponse);
console.log(user);

// 2. Convert back before sending
const toSnake = (obj) =>
  Object.fromEntries(Object.entries(obj).map(([k, v]) => [snakeCase(k), v]));
console.log(toSnake(user));

// 3. Acronyms: preserved by default, normalized on request
console.log(camelCase("API_KEY"), camelCase("API_KEY", { normalize: true }));
