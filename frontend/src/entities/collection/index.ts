export type { Collection, Placement } from "./model/types";
export { getCollection, getCollections } from "./api/collections";
export { COLLECTIONS_PATH, collectionPath } from "./lib/paths";

export type { AdminCollection, CollectionPayload } from "./model/admin-types";

export {
  fetchCollections,
  fetchCollection,
  createCollection,
  updateCollection,
  deleteCollection,
} from "./api/admin";
