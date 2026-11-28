import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";

/** Проверить направление импортов между слоями FSD. */
function restrictLayerImports(layer, forbiddenLayers) {
  return {
    files: [`src/${layer}/**/*.{ts,tsx}`],
    rules: {
      "no-restricted-imports": [
        "error",
        { patterns: forbiddenLayers.map((name) => `@/${name}/**`) },
      ],
    },
  };
}

const eslintConfig = defineConfig([
  ...nextVitals,
  ...nextTs,
  restrictLayerImports("shared", ["entities", "features", "widgets", "app"]),
  restrictLayerImports("entities", ["features", "widgets", "app"]),
  restrictLayerImports("features", ["widgets", "app"]),
  restrictLayerImports("widgets", ["app"]),
  globalIgnores([
    ".next/**",
    "out/**",
    "build/**",
    "next-env.d.ts",
  ]),
]);

export default eslintConfig;
