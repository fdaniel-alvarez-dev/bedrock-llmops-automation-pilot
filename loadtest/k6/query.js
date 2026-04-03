import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  scenarios: {
    normal: { executor: "constant-arrival-rate", rate: 5, timeUnit: "1s", duration: "1m", preAllocatedVUs: 10 },
    burst: { executor: "ramping-arrival-rate", startRate: 5, timeUnit: "1s", preAllocatedVUs: 20, stages: [
      { target: 50, duration: "30s" },
      { target: 5, duration: "30s" },
    ]},
  },
};

const URL = __ENV.QUERY_URL || "http://localhost:3000/query";

export default function () {
  const payload = JSON.stringify({
    question: "How do we restart service X safely?",
    namespace: "platform-docs",
    top_k: 4,
    filters: { document_type: "runbook" },
  });

  const res = http.post(URL, payload, { headers: { "content-type": "application/json" } });
  check(res, { "status is 200 or 400": (r) => r.status === 200 || r.status === 400 });
  sleep(0.1);
}

