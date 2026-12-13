PRAGMA foreign_keys=ON;
CREATE TABLE products(sku TEXT PRIMARY KEY,name TEXT,category TEXT);
CREATE TABLE orders(id INTEGER PRIMARY KEY,day TEXT,buyer TEXT,channel TEXT);
CREATE TABLE order_items(line INTEGER PRIMARY KEY,order_id INTEGER REFERENCES orders,sku TEXT REFERENCES products,qty INTEGER,cents INTEGER);
CREATE TABLE refunds(event INTEGER PRIMARY KEY,line INTEGER REFERENCES order_items,day TEXT,qty INTEGER,cents INTEGER);
INSERT INTO products VALUES ('M','Mug','Home'),('T','Towel','Home'),('P','Pen','Desk'),('N','Notebook','Desk'),('B','Bag','Travel'),('C','Case','Travel');
INSERT INTO orders VALUES (1,'2024-01-31','Ada','Web'),(2,'2024-02-01','Bo',' web '),(3,'2024-02-28','Ada','Shop'),(4,'2024-02-29','Cy',NULL),(5,'2024-03-01','Di','SHOP'),(6,'2024-03-02','Bo','Web'),(7,'2024-03-31','Eli','Shop'),(8,'2024-04-01','Ada','Web');
INSERT INTO order_items VALUES (1,1,'M',2,1000),(2,1,'P',4,200),(3,2,'T',1,1500),(4,3,'P',6,200),(5,3,'N',2,500),(6,4,'B',1,3000),(7,5,'M',1,900),(8,6,'P',3,250),(9,6,'T',2,1400),(10,7,'N',3,500),(11,8,'B',1,3200);
INSERT INTO refunds VALUES (1,1,'2024-02-02',1,1000),(2,4,'2024-03-01',2,400),(3,4,'2024-03-03',1,200),(4,6,'2024-03-04',1,3000);

