with cte as(
    select *,
    sum(weight) over(
        order by turn
    ) as run_weight
    from Queue
)
select person_name
from cte
where run_weight <= 1000
order by run_weight desc
limit 1