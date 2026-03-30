import { useEffect, useState } from "react";
import { HealthcheckResponse, ProbeService } from "@/lib/api/probes";

const HealthcheckPage = () => {
  const [data, setData] = useState<HealthcheckResponse >({status: "ko", errors: ["Loading..."]});

  useEffect(() => {
    ProbeService.healthcheck().then(setData);
  }, []);

  return <pre>{JSON.stringify(data)}</pre>;
};

export default HealthcheckPage;
