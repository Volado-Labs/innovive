-- Innovive year-end report: one compact pull from the client portal store.
-- Supabase project cgnljzfrwjtsmrjggtao (dashboard.voladolabs.ai), table client_metric_observations.
-- Output: one row per series; "vals" is "month:value" pairs for 2026 (empty value = row with no number), "partial" lists months still in progress.
with base as (
  select provider, metric_key,
         coalesce(nullif(dimension_key,''),'-') dk,
         coalesce(dimension_value,'-') dv,
         extract(month from period_start)::int m,
         value_numeric v, is_partial
  from client_metric_observations
  where client_id = 'cc5866dc-009f-45bf-b50b-5acffd53f853'
    and grain = 'month'
    and period_start >= '2026-01-01' and period_start < '2027-01-01'
    and (
      ((dimension_key is null or dimension_key = '') and (provider, metric_key) in (
        ('ga4','sessions'),('ga4','users'),('ga4','engagement_rate'),('ga4','key_events'),('ga4','page_views'),
        ('gsc','clicks'),('gsc','impressions'),('gsc','ctr'),('gsc','position'),
        ('hubspot','leads'),('hubspot','form_submissions'),('hubspot','leads_unclassified'),
        ('klaviyo','campaigns_sent'),('klaviyo','recipients'),('klaviyo','opens'),('klaviyo','clicks'),
        ('linkedin','impressions'),('linkedin','followers'),('linkedin','posts'),('linkedin','post_clicks'),('linkedin','reactions')))
      or (provider='ga4' and metric_key='sessions' and dimension_key='channel')
      or (provider='hubspot' and metric_key='leads' and dimension_key='original_source')
      or (provider='hubspot' and metric_key='submissions_by_type' and dimension_key='inquiry_type')
      or (provider='hubspot' and metric_key='form_submissions' and dimension_key='self_reported_source')
      or (provider='linkedin' and metric_key='impressions' and dimension_key='post')
    )
)
select provider||'|'||metric_key||'|'||dk||'|'||dv as series,
       string_agg(m::text||':'||coalesce(round(v,4)::text,''), ',' order by m) as vals,
       string_agg(case when is_partial then m::text end, ',') as partial
from base
group by 1
order by 1;
