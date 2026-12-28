-- How many questions people ask the agent in each mode, by month (decision 0009). It names nobody.
-- :agent_id is the ID of the agent in Databricks: the last part of its address when it is open.
-- Genie gives another name to a question that comes from a script or a test, so those are counted apart.
SELECT
  date_format(event_date, 'yyyy-MM') AS month,
  CASE WHEN action_name IN ('createConversationMessage', 'genieStartConversationMessage', 'genieCreateConversationMessage')
    THEN 'Chat' ELSE 'Agent' END AS mode,
  CASE WHEN action_name LIKE 'genie%' THEN 'script' ELSE 'person in Genie' END AS asked_by,
  count(*) AS questions
FROM system.access.audit
WHERE service_name = 'aibiGenie'
  AND action_name IN (
    'createConversationMessage', 'createAgenticResponse',
    'genieStartConversationMessage', 'genieCreateConversationMessage', 'genieCreateAgenticResponse')
  AND request_params.space_id = :agent_id
GROUP BY ALL
ORDER BY month, asked_by, mode
