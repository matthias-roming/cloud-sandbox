while ($true) {
  $response = curl.exe -s -o NUL -w "%{http_code}" http://127.0.0.1:60015
  Write-Host $response
  Start-Sleep -Seconds 0.1
}