// Generate a STANDARD Archivist GeoBrief for Istanbul, Turkiye.
//
// Prerequisites:
//   export ARCHIVIST_API_KEY=YOUR_ARCHIVIST_API_KEY
//
// The base URL defaults to https://archivistgeo.com.
// Override with ARCHIVIST_BASE_URL if using a different deployment.
//
// Requires Node.js 18+ (uses global fetch).

const API_KEY = process.env.ARCHIVIST_API_KEY;
if (!API_KEY) {
  console.error("Set ARCHIVIST_API_KEY to your Archivist API key.");
  process.exit(1);
}

const BASE_URL = process.env.ARCHIVIST_BASE_URL || "https://archivistgeo.com";
const QUERY = "Istanbul, Turkiye";
const MODE = "standard";

const url = `${BASE_URL}/api/report?query=${encodeURIComponent(QUERY)}&mode=${MODE}`;

async function main() {
  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${API_KEY}` },
  });

  if (!res.ok) {
    const body = await res.text();
    console.error(`Archivist API returned ${res.status}:`);
    console.error(body);
    process.exit(1);
  }

  const report = await res.json();
  console.log(JSON.stringify(report, null, 2));
}

main().catch((err) => {
  console.error("Request failed:", err.message);
  process.exit(1);
});
