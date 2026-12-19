# 🌫️ FogWatch: Winter Fog Alerts & Route Fog Check

Built for **Winter Hacks – Bharat Builds Tour (WeMakeDevs x AWS)**.

## Problem
Every winter, dense fog across North India (and other regions) causes road accidents, flight and train delays and stranded travellers. Most weather apps show "fog" as an icon, but not *how bad* it is, *when* it will clear, or whether it affects *your route*.

## Solution
FogWatch is a lightweight web app that:
- Shows **live visibility** for any city or your GPS location
- Classifies conditions as **Clear / Mist / Fog / Dense fog** using the WMO definition (fog = visibility under 1 km, dense = under 200 m)
- Gives a **24-hour fog forecast** chart and warns when fog is expected later
- Does a **route fog check**: samples 5 points between two cities and reports the worst visibility on the way
- Gives practical **driving safety advice** for each level

## How it works
1. Open-Meteo Geocoding API converts a city name to coordinates.
2. Open-Meteo Forecast API returns hourly visibility, temperature, dew point and humidity.
3. A rule-based risk model sets the level from visibility, and raises it to "low risk" if the air is near saturation (temperature minus dew point of 1.5°C or less with humidity of 95% or more), which is when fog tends to form.
4. The route checker interpolates waypoints between origin and destination and runs the same check on each.

## Tech stack
HTML, CSS, vanilla JavaScript, Open-Meteo APIs (free, open data, no API key). Hosted on GitHub Pages.

## Run locally
Open `index.html` in a browser. No install or API key needed.

## Future scope (AWS)
- Amazon Bedrock to generate natural-language travel advisories. A starter AWS Lambda function is included in `lambda/lambda_function.py` and the app has a hook for it, but it is **not deployed** in this submission.
- Amazon SNS SMS/email alerts when fog is forecast on a saved route
- Hosting on AWS Amplify
- Real road routing and train/flight delay integration
- Hindi and regional-language voice alerts with Amazon Polly

## Limitations
The route is a straight-line approximation, and the forecast depends on Open-Meteo model data.

## Demo video script (under 3 min)
1. (0:00) Introduce the problem: winter fog and road safety.
2. (0:20) Search "Delhi" and show visibility, level and the 24-hour chart.
3. (1:00) Click "Use my location".
4. (1:30) Route check: Delhi to Lucknow, and explain the waypoints.
5. (2:15) Show the code and explain the risk logic.
6. (2:45) Future scope, then thank you.
