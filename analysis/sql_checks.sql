-- Example checks for a warehouse implementation of this artifact.

select launch_id, count(*) as daily_rows
from daily_metrics
group by launch_id
having count(*) != 35;

select launch_id, readiness_score, data_quality_score
from launches
where readiness_score < 70 and data_quality_score < 80;

select bet_id, initiative, priority_score
from product_bets
order by priority_score desc;
