create database sale;
use sale;
create table sales(sales_id int primary key,p_name varchar(50),category varchar(50),quantity int,price int,city varchar(20));
insert into sales values (1,'laptop','electronics',2,45000,'pune'),(2,'mobile','electronics',5,15000,'mumbaI'),(3,'chair','furniture',4,2000,'nanded'),(4,'table','furniture',2,5000,'pune'),(5,'laptop','electronics',1,45000,'mumbai'),
(6,'mobile','electronics',3,15000,'naned'),(7,'chair','furniture',6,2000,'pune'),(8,'table','furniture',3,5000,'mumbai');
select * from sales;
select p_name,sum(quantity*price)as total_sales from sales group by p_name ;
select city,sum(quantity*price)as total_sales from sales group by city;
select p_name,sum(quantity)as total_quantity from sales group by p_name order by total_quantity desc limit 1;
select city,sum(quantity*price)as total_sales from sales group by city order by  total_sales desc limit 1;
select p_name,sum(quantity*price)as grand_total_sales from sales;