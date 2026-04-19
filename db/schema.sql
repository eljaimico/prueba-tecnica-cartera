CREATE TABLE cartera (
    id SERIAL PRIMARY KEY,
    nombre_entidad TEXT,
    fecha_corte DATE,
    producto TEXT,
    tipo_cartera TEXT,
    saldo NUMERIC
);