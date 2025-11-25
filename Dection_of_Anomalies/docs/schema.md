# Data Schema

| field | type | description |
|---|---|---|
| timestamp | datetime | Event time |
| src_ip | string | Source IP |
| src_port | int | Source port |
| dst_ip | string | Destination IP |
| dst_port | int | Destination port |
| protocol | string | Transport/application protocol |
| action | string | allow/accept/deny/drop |
| device_type | string | Vendor identifier |
| raw_line | string | Original log line |