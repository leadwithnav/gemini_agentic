# Enable these APIs
enable artifactregistry.googleapis.com
        cloudbuild.googleapis.com
        run.googleapis.com

# Deploy on cloud run

adk deploy cloud_run \
  --project=instructor-02 \
  --region=us-central1 \
  --service_name=cme-support-agent \
  --with_ui \
  .

# Check logs

gcloud run services logs read cme-support-agent \
  --project=instructor-02 \
  --region=us-central1 \
  --limit=100

# Run Proxy 

gcloud run services proxy cme-support-agent \
  --project=instructor-02 \
  --region=us-central1 \
  --port=8080

# Open Browser
http://localhost:8080


