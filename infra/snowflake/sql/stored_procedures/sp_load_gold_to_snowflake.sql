-- Sample procedure used by orchestration/scripts/run_medallion_pipeline.py
-- Default call in .env.example:
--   call ANALYTICS.PUBLIC.SP_LOAD_GOLD_TO_SNOWFLAKE();
--
-- Assumptions:
-- 1) Databricks writes daily aggregates into ANALYTICS.PUBLIC.RAW_ORDERS_DAILY
--    with columns: ORDER_DATE, ORDER_COUNT, TOTAL_REVENUE.
-- 2) This procedure upserts into ANALYTICS.MARTS.FCT_ORDERS_DAILY.

create schema if not exists ANALYTICS.MARTS;

create table if not exists ANALYTICS.MARTS.FCT_ORDERS_DAILY (
    ORDER_DATE date not null,
    ORDER_COUNT number(38, 0) not null,
    TOTAL_REVENUE number(18, 2) not null,
    UPDATED_AT timestamp_ntz not null,
    constraint PK_FCT_ORDERS_DAILY primary key (ORDER_DATE)
);

create or replace procedure ANALYTICS.PUBLIC.SP_LOAD_GOLD_TO_SNOWFLAKE()
returns varchar
language sql
execute as owner
as
$$
declare
    v_rows_changed number default 0;
begin
    merge into ANALYTICS.MARTS.FCT_ORDERS_DAILY as T
    using (
        select
            ORDER_DATE::date as ORDER_DATE,
            ORDER_COUNT::number(38,0) as ORDER_COUNT,
            TOTAL_REVENUE::number(18,2) as TOTAL_REVENUE
        from ANALYTICS.PUBLIC.RAW_ORDERS_DAILY
        qualify row_number() over (partition by ORDER_DATE order by ORDER_DATE desc) = 1
    ) as S
    on T.ORDER_DATE = S.ORDER_DATE
    when matched then update set
        T.ORDER_COUNT = S.ORDER_COUNT,
        T.TOTAL_REVENUE = S.TOTAL_REVENUE,
        T.UPDATED_AT = current_timestamp()
    when not matched then insert (
        ORDER_DATE,
        ORDER_COUNT,
        TOTAL_REVENUE,
        UPDATED_AT
    ) values (
        S.ORDER_DATE,
        S.ORDER_COUNT,
        S.TOTAL_REVENUE,
        current_timestamp()
    );

    select coalesce(rows_inserted, 0) + coalesce(rows_updated, 0)
      into :v_rows_changed
      from table(result_scan(last_query_id()));

    return 'SP_LOAD_GOLD_TO_SNOWFLAKE completed. Rows changed: ' || v_rows_changed;
end;
$$;

-- Test run:
-- call ANALYTICS.PUBLIC.SP_LOAD_GOLD_TO_SNOWFLAKE();
