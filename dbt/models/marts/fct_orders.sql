with stg_orders as (
    select * from {{ ref('stg_orders') }}
)

select
    order_date,
    count(*) as order_count,
    sum(amount) as total_revenue,
    avg(amount) as avg_order_value
from stg_orders
group by 1
