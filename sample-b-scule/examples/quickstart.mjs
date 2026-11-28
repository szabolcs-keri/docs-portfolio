import { camelCase, kebabCase, pascalCase, trainCase } from "scule";

console.log(camelCase("user_id"));          // property name
console.log(pascalCase("order-item"));      // class / component name
console.log(kebabCase("PrimaryButton"));    // CSS class / file name
console.log(trainCase("content_type"));     // HTTP header name
