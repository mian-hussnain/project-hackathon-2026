# Autonomous Perception System — Execution Summary Report

**Video Source:** `D:\proj self\perception_system\perception_system\twst vid01.mp4`  
**Report Generated:** `2026-08-16 18:18:31`  

---

## Executive Summary & Telemetry

| Metric | Value |
|---|---|
| **Total Frames Processed** | `1650` |
| **Total Processing Time** | `352.49s` |
| **Average Pipeline FPS** | `4.68 FPS` |
| **Total Tracked Objects** | `88` |
| **Critical Near-Miss Events** | `7` |
| **Collision Warnings Triggered** | `46` |
| **Critical Incidents (TTC < 3s)** | `43` |

### System Risk Distribution
- **SAFE**: 53.9% of frames
- **CAUTION**: 24.5% of frames
- **WARNING**: 15.3% of frames
- **CRITICAL**: 6.3% of frames

---

## Traffic Composition

| Object Class | Detection Count | % Share |
|:---:|:---:|:---:|
| `PEDESTRIAN` | 1461 | 30.5% |
| `CAR` | 1345 | 28.0% |
| `MOTORCYCLE` | 1131 | 23.6% |
| `TRUCK` | 417 | 8.7% |
| `RICKSHAW` | 398 | 8.3% |
| `BICYCLE` | 18 | 0.4% |
| `BUS` | 14 | 0.3% |
| `TRAFFIC_LIGHT` | 12 | 0.3% |

---

## Tracked Objects Overview

| Track ID | Class | Min Est. Distance | Max Rel. Speed | Min TTC | Primary Lane | Risk Alerts |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **ID1** | `CAR` | `19.8m` | `39.9 km/h` | `3.0s` | `EGO LANE` | `0 Critical / 13 Warning` |
| **ID2** | `CAR` | `7.6m` | `7.4 km/h` | `4.3s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID3** | `TRUCK` | `3.5m` | `13.7 km/h` | `1.2s` | `EGO LANE` | `0 Critical / 5 Warning` |
| **ID4** | `RICKSHAW` | `11.3m` | `6.5 km/h` | `11.1s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID5** | `MOTORCYCLE` | `16.1m` | `43.1 km/h` | `3.0s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID6** | `MOTORCYCLE` | `25.7m` | `0.7 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID7** | `RICKSHAW` | `10.0m` | `3.7 km/h` | `12.1s` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID8** | `CAR` | `4.1m` | `13.4 km/h` | `1.7s` | `EGO LANE` | `0 Critical / 6 Warning` |
| **ID9** | `CAR` | `25.1m` | `1.1 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID10** | `CAR` | `30.4m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID11** | `RICKSHAW` | `35.7m` | `17.1 km/h` | `10.0s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID12** | `PEDESTRIAN` | `20.4m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID13** | `CAR` | `5.8m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID14** | `RICKSHAW` | `22.9m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID15** | `PEDESTRIAN` | `7.0m` | `46.2 km/h` | `2.3s` | `LEFT LANE` | `0 Critical / 2 Warning` |
| **ID16** | `PEDESTRIAN` | `8.7m` | `64.8 km/h` | `0.6s` | `EGO LANE` | `14 Critical / 2 Warning` |
| **ID17** | `CAR` | `33.8m` | `5.7 km/h` | `28.0s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID18** | `RICKSHAW` | `27.1m` | `112.9 km/h` | `1.2s` | `EGO LANE` | `14 Critical / 4 Warning` |
| **ID19** | `PEDESTRIAN` | `4.1m` | `0.5 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID20** | `MOTORCYCLE` | `5.4m` | `3.6 km/h` | `6.1s` | `EGO LANE` | `0 Critical / 14 Warning` |
| **ID21** | `CAR` | `48.2m` | `22.1 km/h` | `9.9s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID22** | `CAR` | `39.1m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID23** | `TRAFFIC_LIGHT` | `18.4m` | `5.8 km/h` | `12.1s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID24** | `TRUCK` | `7.2m` | `28.4 km/h` | `2.0s` | `EGO LANE` | `0 Critical / 14 Warning` |
| **ID25** | `MOTORCYCLE` | `27.1m` | `21.0 km/h` | `5.6s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID26** | `TRAFFIC_LIGHT` | `12.4m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID27** | `CAR` | `44.0m` | `58.7 km/h` | `3.3s` | `EGO LANE` | `0 Critical / 8 Warning` |
| **ID28** | `CAR` | `11.0m` | `64.9 km/h` | `1.3s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID29** | `PEDESTRIAN` | `20.2m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID30** | `PEDESTRIAN` | `13.9m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID31** | `RICKSHAW` | `7.8m` | `20.2 km/h` | `2.8s` | `EGO LANE` | `0 Critical / 4 Warning` |
| **ID32** | `CAR` | `34.9m` | `0.0 km/h` | `N/A` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID33** | `TRUCK` | `23.2m` | `26.5 km/h` | `4.5s` | `EGO LANE` | `0 Critical / 1 Warning` |
| **ID34** | `RICKSHAW` | `16.6m` | `10.4 km/h` | `7.6s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID35** | `MOTORCYCLE` | `5.0m` | `30.4 km/h` | `0.9s` | `EGO LANE` | `5 Critical / 17 Warning` |
| **ID36** | `TRUCK` | `9.5m` | `12.0 km/h` | `3.3s` | `EGO LANE` | `0 Critical / 6 Warning` |
| **ID37** | `TRAFFIC_LIGHT` | `14.2m` | `1.1 km/h` | `48.0s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID38** | `MOTORCYCLE` | `5.6m` | `1.3 km/h` | `15.7s` | `EGO LANE` | `0 Critical / 3 Warning` |
| **ID39** | `PEDESTRIAN` | `33.7m` | `13.2 km/h` | `11.5s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID40** | `CAR` | `5.0m` | `9.2 km/h` | `5.0s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID41** | `TRUCK` | `15.3m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID42** | `MOTORCYCLE` | `10.5m` | `16.1 km/h` | `4.0s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID43** | `BICYCLE` | `5.6m` | `240.0 km/h` | `0.4s` | `EGO LANE` | `16 Critical / 28 Warning` |
| **ID44** | `MOTORCYCLE` | `6.2m` | `129.9 km/h` | `1.0s` | `EGO LANE` | `14 Critical / 44 Warning` |
| **ID45** | `MOTORCYCLE` | `6.6m` | `24.3 km/h` | `2.5s` | `EGO LANE` | `0 Critical / 13 Warning` |
| **ID46** | `MOTORCYCLE` | `5.9m` | `20.0 km/h` | `1.9s` | `EGO LANE` | `0 Critical / 29 Warning` |
| **ID47** | `PEDESTRIAN` | `9.7m` | `5.5 km/h` | `10.3s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID48** | `PEDESTRIAN` | `17.0m` | `26.3 km/h` | `3.8s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID49** | `PEDESTRIAN` | `9.5m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID50** | `PEDESTRIAN` | `21.4m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID51** | `PEDESTRIAN` | `31.6m` | `0.0 km/h` | `N/A` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID52** | `PEDESTRIAN` | `12.5m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID53** | `PEDESTRIAN` | `11.7m` | `22.9 km/h` | `2.4s` | `EGO LANE` | `4 Critical / 12 Warning` |
| **ID54** | `PEDESTRIAN` | `11.3m` | `69.6 km/h` | `0.9s` | `EGO LANE` | `12 Critical / 17 Warning` |
| **ID55** | `MOTORCYCLE` | `8.4m` | `18.7 km/h` | `4.2s` | `EGO LANE` | `0 Critical / 3 Warning` |
| **ID56** | `PEDESTRIAN` | `5.4m` | `5.7 km/h` | `4.4s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID57** | `PEDESTRIAN` | `5.6m` | `1.7 km/h` | `13.9s` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID58** | `CAR` | `78.0m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID59** | `PEDESTRIAN` | `11.0m` | `2.2 km/h` | `22.0s` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID60** | `CAR` | `76.2m` | `17.7 km/h` | `19.1s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID61** | `PEDESTRIAN` | `68.4m` | `4.3 km/h` | `57.7s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID62** | `MOTORCYCLE` | `24.7m` | `26.4 km/h` | `3.8s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID63** | `PEDESTRIAN` | `55.7m` | `23.1 km/h` | `11.7s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID64** | `RICKSHAW` | `27.2m` | `81.7 km/h` | `1.6s` | `EGO LANE` | `7 Critical / 3 Warning` |
| **ID65** | `MOTORCYCLE` | `11.8m` | `30.6 km/h` | `1.8s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID66** | `MOTORCYCLE` | `18.2m` | `3.7 km/h` | `22.0s` | `OFF-ROAD` | `0 Critical / 0 Warning` |
| **ID67** | `TRUCK` | `8.2m` | `53.5 km/h` | `1.4s` | `EGO LANE` | `11 Critical / 15 Warning` |
| **ID68** | `PEDESTRIAN` | `25.3m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID69** | `MOTORCYCLE` | `11.7m` | `15.3 km/h` | `4.3s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID70** | `CAR` | `86.0m` | `4.0 km/h` | `78.8s` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID71** | `CAR` | `100.0m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID72** | `CAR` | `50.9m` | `29.3 km/h` | `7.5s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID73** | `BICYCLE` | `5.0m` | `18.8 km/h` | `1.8s` | `EGO LANE` | `1 Critical / 31 Warning` |
| **ID74** | `BICYCLE` | `25.8m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID75** | `MOTORCYCLE` | `19.1m` | `1.5 km/h` | `46.8s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID76** | `CAR` | `93.3m` | `19.8 km/h` | `17.6s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID77** | `RICKSHAW` | `92.6m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID78** | `MOTORCYCLE` | `10.4m` | `0.0 km/h` | `N/A` | `LEFT LANE` | `0 Critical / 0 Warning` |
| **ID79** | `PEDESTRIAN` | `31.2m` | `13.5 km/h` | `12.5s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID80** | `PEDESTRIAN` | `20.1m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID81** | `CAR` | `5.9m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID82** | `CAR` | `57.9m` | `12.5 km/h` | `20.5s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID83** | `MOTORCYCLE` | `15.8m` | `49.2 km/h` | `1.9s` | `EGO LANE` | `8 Critical / 14 Warning` |
| **ID84** | `PEDESTRIAN` | `23.7m` | `23.1 km/h` | `4.4s` | `EGO LANE` | `0 Critical / 2 Warning` |
| **ID85** | `PEDESTRIAN` | `24.1m` | `0.7 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID86** | `MOTORCYCLE` | `17.0m` | `11.3 km/h` | `6.2s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID87** | `CAR` | `46.6m` | `14.4 km/h` | `13.7s` | `EGO LANE` | `0 Critical / 0 Warning` |
| **ID88** | `PEDESTRIAN` | `35.4m` | `0.0 km/h` | `N/A` | `EGO LANE` | `0 Critical / 0 Warning` |

---

## Critical & Warning Events Timeline

| Frame | Time | Track ID | Object Class | Risk Level | Est. Distance | Rel. Speed | TTC | Lane Position |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| F111 | `18:13:00` | **ID3** | `TRUCK` | WARNING | `3.6m` | `12.2 km/h` | `1.9` | `LEFT LANE` |
| F133 | `18:13:04` | **ID1** | `CAR` | WARNING | `22.1m` | `23.0 km/h` | `4.1` | `EGO LANE` |
| F237 | `18:13:25` | **ID1** | `CAR` | WARNING | `23.8m` | `25.6 km/h` | `4.4` | `EGO LANE` |
| F237 | `18:13:25` | **ID8** | `TRUCK` | WARNING | `5.8m` | `10.6 km/h` | `2.1` | `LEFT LANE` |
| F284 | `18:13:37` | **ID18** | `BUS` | WARNING | `31.1m` | `54.2 km/h` | `3.1` | `EGO LANE` |
| F298 | `18:13:40` | **ID15** | `CAR` | WARNING | `7.0m` | `42.2 km/h` | `4.5` | `EGO LANE` |
| F299 | `18:13:40` | **ID18** | `RICKSHAW` | **CRITICAL** | `30.1m` | `33.8 km/h` | `2.5` | `EGO LANE` |
| F302 | `18:13:42` | **ID20** | `MOTORCYCLE` | WARNING | `6.1m` | `1.1 km/h` | `20.8` | `EGO LANE` |
| F318 | `18:13:46` | **ID16** | `PEDESTRIAN` | WARNING | `8.7m` | `40.1 km/h` | `3.5` | `EGO LANE` |
| F333 | `18:13:50` | **ID16** | `PEDESTRIAN` | **CRITICAL** | `9.5m` | `60.1 km/h` | `0.7` | `EGO LANE` |
| F362 | `18:13:58` | **ID24** | `PEDESTRIAN` | WARNING | `20.6m` | `25.9 km/h` | `4.0` | `EGO LANE` |
| F396 | `18:14:06` | **ID27** | `CAR` | WARNING | `44.0m` | `57.2 km/h` | `4.0` | `EGO LANE` |
| F398 | `18:14:07` | **ID1** | `CAR` | WARNING | `28.1m` | `34.3 km/h` | `4.4` | `EGO LANE` |
| F411 | `18:14:09` | **ID27** | `CAR` | WARNING | `46.8m` | `37.9 km/h` | `4.1` | `EGO LANE` |
| F431 | `18:14:15` | **ID24** | `RICKSHAW` | WARNING | `9.0m` | `22.4 km/h` | `2.0` | `LEFT LANE` |
| F488 | `18:14:31` | **ID31** | `RICKSHAW` | WARNING | `14.9m` | `14.3 km/h` | `4.5` | `EGO LANE` |
| F551 | `18:14:45` | **ID33** | `TRUCK` | WARNING | `23.2m` | `20.6 km/h` | `4.5` | `EGO LANE` |
| F567 | `18:14:49` | **ID35** | `MOTORCYCLE` | WARNING | `20.8m` | `26.3 km/h` | `4.4` | `EGO LANE` |
| F594 | `18:14:55` | **ID35** | `MOTORCYCLE` | WARNING | `7.5m` | `25.3 km/h` | `2.0` | `LEFT LANE` |
| F610 | `18:14:58` | **ID36** | `TRUCK` | WARNING | `10.2m` | `10.0 km/h` | `4.3` | `EGO LANE` |
| F616 | `18:15:00` | **ID35** | `PEDESTRIAN` | WARNING | `8.6m` | `25.0 km/h` | `0.9` | `LEFT LANE` |
| F625 | `18:15:02` | **ID38** | `MOTORCYCLE` | WARNING | `5.6m` | `1.0 km/h` | `N/A` | `EGO LANE` |
| F631 | `18:15:03` | **ID35** | `PEDESTRIAN` | **CRITICAL** | `6.8m` | `10.2 km/h` | `1.9` | `EGO LANE` |
| F736 | `18:15:24` | **ID43** | `MOTORCYCLE` | WARNING | `13.5m` | `234.3 km/h` | `4.4` | `EGO LANE` |
| F751 | `18:15:27` | **ID43** | `MOTORCYCLE` | **CRITICAL** | `13.3m` | `14.6 km/h` | `2.3` | `EGO LANE` |
| F868 | `18:15:51` | **ID46** | `PEDESTRIAN` | WARNING | `20.3m` | `19.7 km/h` | `4.2` | `EGO LANE` |
| F898 | `18:15:57` | **ID43** | `MOTORCYCLE` | WARNING | `14.7m` | `13.4 km/h` | `4.4` | `EGO LANE` |
| F913 | `18:16:00` | **ID43** | `MOTORCYCLE` | WARNING | `9.8m` | `12.0 km/h` | `3.3` | `EGO LANE` |
| F918 | `18:16:01` | **ID44** | `CAR` | WARNING | `29.7m` | `123.7 km/h` | `3.2` | `EGO LANE` |
| F928 | `18:16:04` | **ID46** | `MOTORCYCLE` | WARNING | `15.6m` | `14.0 km/h` | `4.5` | `EGO LANE` |

*+ 23 additional events logged in JSON report.*

---

## Output Files
- **Annotated Video**: `outputs/`
- **Frame-by-Frame CSV Log**: `frame_log_twst vid01.csv`
- **Critical Incidents CSV**: `incidents_twst vid01.csv` (43 incidents)

---
*Report automatically generated by Autonomous Driving Perception System.*
