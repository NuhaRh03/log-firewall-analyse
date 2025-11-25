export const mock = {
  sources: [
    { id: 1, name: "Cisco ASA", reliability: 80, update_freq_minutes: 5, last_update: new Date(), lineage: "Firewall logs -> Parser -> Preprocessor -> Model" },
    { id: 2, name: "Palo Alto", reliability: 85, update_freq_minutes: 5, last_update: new Date(), lineage: "Firewall logs -> Parser -> Preprocessor -> Model" },
    { id: 3, name: "Fortinet", reliability: 78, update_freq_minutes: 5, last_update: new Date(), lineage: "Firewall logs -> Parser -> Preprocessor -> Model" },
  ],
  results: [
    { id: 1, source_id: 1, event_time: new Date(), score: 0.12, model_flag: 1, rule_flag: 1, src_ip: "10.0.0.1", dst_ip: "10.0.0.2", protocol: "tcp", action: "allow" },
    { id: 2, source_id: 2, event_time: new Date(), score: 0.03, model_flag: 0, rule_flag: 0, src_ip: "10.0.0.3", dst_ip: "10.0.0.4", protocol: "tcp", action: "deny" },
  ],
  recommendations: [
    { id: 1, title: "Block suspected port scan", steps: "Add firewall rule to rate-limit connection attempts; Monitor source IP", priority: 1, effort: "medium", status: "pending", created_at: new Date() },
    { id: 2, title: "Investigate denied traffic spike", steps: "Check deny logs; Verify policy changes", priority: 2, effort: "low", status: "pending", created_at: new Date() },
  ],
};