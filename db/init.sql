CREATE TABLE products (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT NOT NULL
);

INSERT INTO products (id, name, description) VALUES
 (1, 'Croissant',  'Butter croissant, baked daily'),
 (2, 'Baguette',   'Crusty French baguette'),
 (3, 'Eclair',     'Chocolate eclair'),
 (4, 'Brioche',    'Sweet brioche bun');

-- Hidden table: the target of the attack.
CREATE TABLE secrets (
    id   INTEGER PRIMARY KEY,
    flag TEXT NOT NULL
);

INSERT INTO secrets (id, flag) VALUES (1, 'CODE213{bakery_flag_sqli_2026}');
