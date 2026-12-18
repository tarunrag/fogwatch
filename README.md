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
3. A rule-based risk model sets the level from visibility, and raises it to "low risk" if air is near saturation (temperature minus dew point of 1.5°C or less with humidity of 95% or more), which is when fog tends to form.
4. The route checker interpolates waypoints between origin and destination and runs the same check on each.

## Tech stack
HTML, CSS, vanilla JavaScript, Open-Meteo APIs (free, no API key), **Amazon Bedrock** (AI advisory), **AWS Lambda** (Python, Function URL), **AWS Amplify Hosting** (website).

## AI advisory with Amazon Bedrock
The **✨ AI travel advisory** button sends the location, current level and hourly visibility to an AWS Lambda function (`lambda/lambda_function.py`). The function calls Amazon Bedrock (Converse API, Amazon Nova model) and returns a short advisory with the best and worst times to travel plus safety tips. The browser never holds AWS credentials. If the advisory service is down, the rule-based advice still works.

Architecture: Browser → Lambda Function URL → Amazon Bedrock

## Run locally
Open `index.html` in a browser. No install or API key needed.

## Deploy on AWS (Amplify Hosting)
1. Push this repo to GitHub.
2. AWS Console → Amplify → Host web app → connect the GitHub repo → deploy.
3. Use the generated `https://...amplifyapp.com` URL in your demo.

## Future scope
- Amazon SNS SMS/email alerts when fog is forecast on a saved route
- Real road routing and train/flight delay integration
- Hindi and regional-language voice alerts with Amazon Polly

## Limitations
The route is a straight-line approximation, and the forecast depends on Open-Meteo model data.

## Demo video script (under 3 min)
1. (0:00) Introduce the problem: winter fog and road safety.
2. (0:20) Search "Delhi" and show visibility, level and the 24-hour chart.
3. (1:00) Click "Use my location".
4. (1:30) Route check: Delhi to Lucknow, and explain the waypoints.
5. (2:15) Show the code and AWS Amplify deployment.
6. (2:45) Future scope, then thank you.
