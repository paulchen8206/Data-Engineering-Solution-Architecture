with source_orders as (
    select
        order_id,
        customer_id,
        amount,
        currency,
        event_ts::timestamp_ntz as event_ts
    from {{ source('raw', 'RAW_ORDERS') }}
)

select
    order_id,
    customer_id,
    amount,
    currency,
    event_ts,
    date_trunc('day', event_ts) as order_date
from source_orders
