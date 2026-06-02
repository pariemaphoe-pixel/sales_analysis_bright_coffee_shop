--Geting a feel of how our data is recorded what it contains
select * from `workspace`.`default`.`bright_coffee_shop_case_study_1` limit 100;

---View of how hat our categories are
select distinct product_category
from `workspace`.`default`.`bright_coffee_shop_case_study_1`;

---Calculating revenue per each store location so that we can see how each location is perfoming
select distinct store_location,Sum(transaction_qty*unit_price)as Revenue
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
Group by store_location ;

---AVG
select distinct store_location,Avg(transaction_qty*unit_price)as Avg_Revenue
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
Group by store_location ;

select distinct store_location,Avg(transaction_qty)as Avg_transaction_qty
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
Group by store_location ;

---Count number of transaction per store location
select distinct store_location,Count(transaction_qty)as Num_of_transaction_qty
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
Group by store_location ;

---We need to see were the product is coffee only
select *
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
where product_category = 'Coffee';

select *
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
where product_category = 'Coffee' and unit_price > 10;

---Min and Max
select 
min(unit_price),max(unit_price)
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
;

---Shortening or statements by using in
select transaction_date,transaction_qty,product_category
from `workspace`.`default`.`bright_coffee_shop_case_study_1`
where product_category in ('Drinking Chocolate','Tea','Coffee');

Alter table`workspace`.`default`.`bright_coffee_shop_case_study_1`
add column clean_transaction_time timestamp;

update `workspace`.`default`.`bright_coffee_shop_case_study_1`
set clean_transaction_time=timestamp(transaction_time);

alter table `workspace`.`default`.`bright_coffee_shop_case_study_1`
set tblproperties ('delta.columnMapping.mode'='name');
Alter table`workspace`.`default`.`bright_coffee_shop_case_study_1`
drop column clean_transaction_time ;
---Adding a column for time stamp only used string data type so that it doesnt extract the date and everything else but the time
Alter table`workspace`.`default`.`bright_coffee_shop_case_study_1`
add column clean_transaction_time string;

update `workspace`.`default`.`bright_coffee_shop_case_study_1`
set clean_transaction_time=date_format(transaction_time,'HH:mm:ss');


select * from `workspace`.`default`.`bright_coffee_shop_case_study_1`;

---making sure the unit price is uniform

select cast(unit_price as decimal(10,2))as formated_unit_price
from `workspace`.`default`.`bright_coffee_shop_case_study_1`;

---Revenue
select sum(transaction_qty*unit_price)as total_amount
from `workspace`.`default`.`bright_coffee_shop_case_study_1`;

---Grouping in time buckets we are finding total sales per hour to get the pick hour sale
select 
    date_trunc('hour',clean_transaction_time)as sales_per_hour,
    sum(cast(transaction_qty*unit_price as decimal(10,2)))as total_sales,
    count(*) as total_transaction
    from `workspace`.`default`.`bright_coffee_shop_case_study_1`
    group by 1
    order by sales_per_hour ASC;

    ----Time bucket in 15min interval

    select 
        window(clean_transaction_time,'15 minutes').start as time_bucket,
        sum(cast(transaction_qty*unit_price as decimal(10,2)))as total_sales
        from `workspace`.`default`.`bright_coffee_shop_case_study_1`
    group by 1
    order by total_sales ASC;
---Checking which time we generat most revenue

    SELECT
    store_location,

   CASE
    WHEN HOUR(clean_transaction_time) BETWEEN 5 AND 11 THEN 'Morning'
    WHEN HOUR(clean_transaction_time) BETWEEN 12 AND 16 THEN 'Afternoon'
    WHEN HOUR(clean_transaction_time) BETWEEN 17 AND 20 THEN 'Evening'
    ELSE 'Night'
END
     AS time_period,

    SUM(CAST(transaction_qty * unit_price AS DECIMAL(10,2))) AS total_sales

FROM workspace.default.bright_coffee_shop_case_study_1

GROUP BY
    store_location,

   CASE
    WHEN HOUR(clean_transaction_time) BETWEEN 5 AND 11 THEN 'Morning'
    WHEN HOUR(clean_transaction_time) BETWEEN 12 AND 16 THEN 'Afternoon'
    WHEN HOUR(clean_transaction_time) BETWEEN 17 AND 20 THEN 'Evening'
    ELSE 'Night'
END
    

ORDER BY store_location, total_sales DESC;
---select * FROM workspace.default.bright_coffee_shop_case_study_1

select
product_category,
sum(unit_price*transaction_qty)as Revenue_per_product_category
from workspace.default.bright_coffee_shop_case_study_1
group by product_category
order by Revenue_per_product_category desc;


---The busiest day
select 
date_format(transaction_date,'EEEE') as day_name,
count(distinct transaction_id)as total_transactions,
sum(cast(unit_price*transaction_qty as decimal(10,2))) as revenue_per_day,
product_category
from workspace.default.bright_coffee_shop_case_study_1
group by date_format(transaction_date,'EEEE'),product_category
order by revenue_per_day desc;

---Weekend and weekdays

select 
case
    when dayofweek(transaction_date) in (1,7) then 'weekend'
    else 'weekday' end as day_type,
    sum(unit_price*transaction_qty)as tottal_sales
    from workspace.default.bright_coffee_shop_case_study_1
    group by case
    when dayofweek(transaction_date) in (1,7) then 'weekend'
    else 'weekday' end ;

---Which month are strongest
select 
monthname(transaction_date)as month_of_the_year,
sum(unit_price*transaction_qty),store_location
from  workspace.default.bright_coffee_shop_case_study_1
group by monthname(transaction_date),store_location
order by sum(unit_price*transaction_qty) desc;

---Top 10 selling products
select product_type,sum(transaction_qty),
sum(unit_price*transaction_qty)as total_sales
from  workspace.default.bright_coffee_shop_case_study_1
group by product_type
order by  sum(unit_price*transaction_qty);

---product preference by store
select 
     store_location,product_category,product_type,
     sum(transaction_qty)as total_qty_sold,sum(transaction_qty*unit_price)as total_sales
from  workspace.default.bright_coffee_shop_case_study_1
group by store_location,product_category,product_type
order by store_location,total_qty_sold desc;

---Correlation 
select 
corr(transaction_qty,transaction_qty*unit_price)as qty_revenue_corr
from workspace.default.bright_coffee_shop_case_study_1;

---select * from  workspace.default.bright_coffee_shop_case_study_1

select 
store_id,product_category,month(transaction_date),
sum(transaction_qty)as total_qty,sum(transaction_qty*unit_price)as revenue,
corr(sum(transaction_qty),sum(transaction_qty*unit_price)) over (partition by store_id,product_category)as segment_correlation
from workspace.default.bright_coffee_shop_case_study_1
group by store_id,product_category,month(transaction_date)
order by store_id,segment_correlation desc;