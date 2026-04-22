# Set Project Context
gcloud config set project agenticaimlopsplatform

# 1. Store Firebase Admin Service Account JSON
gcloud secrets create FIREBASE_SERVICE_ACCOUNT --replication-policy="automatic"
gcloud secrets versions add FIREBASE_SERVICE_ACCOUNT --data-file=firebase-service-account.json

# 2. Store Database Connection String (Ensure you update the password in .env before running this)
$dbUrl = (Get-Content .env -Raw) -match 'DATABASE_URL=(.*)'
if ($matches) {
    $dbUrlValue = $matches[1].Trim()
    $dbUrlValue | Out-File -FilePath temp_db_url.txt -NoNewline
    gcloud secrets create DATABASE_URL --replication-policy="automatic"
    gcloud secrets versions add DATABASE_URL --data-file=temp_db_url.txt
    Remove-Item temp_db_url.txt
}

Write-Output "Secrets deployed to Google Cloud Secret Manager."
