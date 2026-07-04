Analyze the web server log file located at `/app/access.log` and generate a structured JSON traffic summary report. Your output must be written exactly to `/app/report.json`.

Please implement your parsing strategy to extract fields according to standard HTTP logs. Status codes greater than or equal to 400 must be treated as errors. The structure of the generated JSON output must match exactly the specifications outlined below.

Success Criteria:
1. A valid JSON report file must be created exactly at the absolute path `/app/report.json`.
2. The JSON object must contain exactly three top-level keys: "total_requests", "error_count", and "path_distribution".
3. The values for "total_requests" and "error_count" must match the accurate tally parsed from the log file.
4. The value of "path_distribution" must be a dictionary object mapping individual absolute request paths (e.g., "/index.html") to their respective integer request counts.
