curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions \
  -d '{
    "model": "deepseek-ai/deepseek-v4.1-flash-maas",
    "messages": [
      {"role": "user", "content": "Who are you?"}
    ]
  }'