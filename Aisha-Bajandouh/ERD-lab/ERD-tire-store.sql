CREATE TABLE "vendors" (
  "vendor_id" SERIAL PRIMARY KEY,
  "vendor_name" VARCHAR(50) NOT NULL
);

CREATE TABLE "model" (
  "model_id" SERIAL PRIMARY KEY,
  "model_name" VARCHAR(50) NOT NULL,
  "vendor_id" SERIAL
);

CREATE TABLE "size" (
  "size_id" SERIAL PRIMARY KEY,
  "width" INT NOT NULL,
  "aspect_ratio" INT NOT NULL,
  "diameter" INT NOT NULL,
  "model_id" SERIAL
);

CREATE TABLE "inventory" (
  "inventory_id" SERIAL PRIMARY KEY,
  "quantity" INT,
  "vendor_id" SERIAL,
  "model_id" SERIAL,
  "size_id" SERIAL
);

ALTER TABLE "model" ADD FOREIGN KEY ("vendor_id") REFERENCES "vendors" ("vendor_id");

ALTER TABLE "size" ADD FOREIGN KEY ("model_id") REFERENCES "model" ("model_id");

ALTER TABLE "inventory" ADD FOREIGN KEY ("vendor_id") REFERENCES "vendors" ("vendor_id");

ALTER TABLE "inventory" ADD FOREIGN KEY ("model_id") REFERENCES "model" ("model_id");

ALTER TABLE "inventory" ADD FOREIGN KEY ("size_id") REFERENCES "size" ("size_id");
