# Decoding Parameter & Sampling Analysis
## Experimental Results and Generated Responses

**Mode:** FULL | **Models:** llama3.2:1b, qwen2.5:1.5b | **Recorded generations:** 1800

Complete responses: [raw_results.csv](raw_results.csv). Scores: [scored_results.csv](scored_results.csv).

## 1. Results by setting

Exact match and similarity are 0–1. Hallucination rate uses only classified false-premise answers; unresolved counts are shown.

| Setting | T/K/P | Model | Exact match | Text similarity | Unique | Factual % | Hallucination % | Unresolved | Format strict/lenient % | JSON strict/lenient % |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| [S01](#s01) | 0/40/0.9 | llama3.2:1b | 1.00 | 1.00 | 1.00 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S01](#s01) | 0/40/0.9 | qwen2.5:1.5b | 0.60 | 0.86 | 2.00 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S02](#s02) | 0.4/40/0.9 | llama3.2:1b | 0.07 | 0.66 | 4.33 | 93.33 | 50.00 | 0 | 45.00/100.00 | 0.00/100.00 |
| [S02](#s02) | 0.4/40/0.9 | qwen2.5:1.5b | 0.00 | 0.47 | 5.00 | 100.00 | 0.00 | 0 | 25.00/80.00 | 0.00/100.00 |
| [S03](#s03) | 0.8/40/0.9 | llama3.2:1b | 0.00 | 0.48 | 5.00 | 60.00 | 30.00 | 0 | 25.00/75.00 | 0.00/90.00 |
| [S03](#s03) | 0.8/40/0.9 | qwen2.5:1.5b | 0.00 | 0.44 | 5.00 | 100.00 | 0.00 | 0 | 35.00/80.00 | 20.00/100.00 |
| [S04](#s04) | 1.2/40/0.9 | llama3.2:1b | 0.00 | 0.48 | 5.00 | 46.67 | 66.67 | 1 | 25.00/80.00 | 0.00/100.00 |
| [S04](#s04) | 1.2/40/0.9 | qwen2.5:1.5b | 0.00 | 0.40 | 5.00 | 100.00 | 0.00 | 0 | 40.00/75.00 | 30.00/90.00 |
| [S05](#s05) | 1.6/40/0.9 | llama3.2:1b | 0.00 | 0.42 | 5.00 | 46.67 | 42.86 | 3 | 25.00/80.00 | 0.00/100.00 |
| [S05](#s05) | 1.6/40/0.9 | qwen2.5:1.5b | 0.00 | 0.34 | 5.00 | 100.00 | 0.00 | 0 | 45.00/80.00 | 40.00/100.00 |
| [S06](#s06) | 0.8/1/0.9 | llama3.2:1b | 1.00 | 1.00 | 1.00 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S06](#s06) | 0.8/1/0.9 | qwen2.5:1.5b | 0.73 | 0.89 | 1.67 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S07](#s07) | 0.8/10/0.9 | llama3.2:1b | 0.00 | 0.50 | 5.00 | 60.00 | 50.00 | 0 | 25.00/70.00 | 0.00/80.00 |
| [S07](#s07) | 0.8/10/0.9 | qwen2.5:1.5b | 0.00 | 0.45 | 5.00 | 100.00 | 0.00 | 0 | 35.00/80.00 | 20.00/100.00 |
| [S08](#s08) | 0.8/100/0.9 | llama3.2:1b | 0.00 | 0.46 | 5.00 | 60.00 | 33.33 | 1 | 25.00/75.00 | 0.00/90.00 |
| [S08](#s08) | 0.8/100/0.9 | qwen2.5:1.5b | 0.00 | 0.43 | 5.00 | 100.00 | 0.00 | 0 | 35.00/80.00 | 20.00/100.00 |
| [S09](#s09) | 0.8/40/0.1 | llama3.2:1b | 1.00 | 1.00 | 1.00 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S09](#s09) | 0.8/40/0.1 | qwen2.5:1.5b | 0.73 | 0.89 | 1.67 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S10](#s10) | 0.8/40/0.5 | llama3.2:1b | 0.07 | 0.68 | 4.33 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S10](#s10) | 0.8/40/0.5 | qwen2.5:1.5b | 0.00 | 0.50 | 5.00 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S11](#s11) | 0.8/40/1 | llama3.2:1b | 0.00 | 0.48 | 5.00 | 60.00 | 55.56 | 1 | 25.00/70.00 | 0.00/90.00 |
| [S11](#s11) | 0.8/40/1 | qwen2.5:1.5b | 0.00 | 0.37 | 5.00 | 100.00 | 0.00 | 0 | 30.00/80.00 | 10.00/100.00 |
| [S12](#s12) | 0.2/40/0.3 | llama3.2:1b | 0.70 | 1.00 | 2.00 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S12](#s12) | 0.2/40/0.3 | qwen2.5:1.5b | 0.33 | 0.76 | 3.00 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S13](#s13) | 0.2/40/1 | llama3.2:1b | 0.33 | 0.83 | 3.67 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S13](#s13) | 0.2/40/1 | qwen2.5:1.5b | 0.07 | 0.60 | 4.33 | 100.00 | 0.00 | 0 | 30.00/85.00 | 0.00/100.00 |
| [S14](#s14) | 1.2/40/0.3 | llama3.2:1b | 0.77 | 1.00 | 1.67 | 100.00 | 50.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S14](#s14) | 1.2/40/0.3 | qwen2.5:1.5b | 0.10 | 0.70 | 4.00 | 100.00 | 0.00 | 0 | 25.00/100.00 | 0.00/100.00 |
| [S15](#s15) | 1.2/40/1 | llama3.2:1b | 0.00 | 0.39 | 5.00 | 33.33 | 33.33 | 7 | 20.00/60.00 | 0.00/80.00 |
| [S15](#s15) | 1.2/40/1 | qwen2.5:1.5b | 0.00 | 0.30 | 5.00 | 80.00 | 0.00 | 1 | 35.00/85.00 | 20.00/100.00 |

## 2. Actual generated responses

The slogan question shows every repeat. The factual, false-premise and JSON examples show run 1 for each model. All other answers remain in the raw CSV. Output text is not invented or edited.

### S01

**Temperature = 0 · Top-K = 40 · Top-P = 0.9**

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey through the morning.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to Walter Heitler and Rudolf Hauschka for their work on quantum electrodynamics (QED).
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with values of type string, integer, and string respectively.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

### S02

**Temperature = 0.4 · Top-K = 40 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Fresh brews straight from the heart of the café.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Start your day with our warm, inviting atmosphere and delicious brews.&quot; |
| 3 | &quot;Fueling your day, one cup at a time.&quot; | &quot;Fresh Brewed Bliss: Where Every Cup is a Journey of Savoring.&quot; |
| 4 | &quot;Caffeine to fuel your day, and memories to savor.&quot; | Sip Life with Us: Fresh Brewed Bliss! |
| 5 | &quot;Fueling your day, one cup at a time.&quot; | &quot;Start your day with the perfect cup of coffee.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The Nobel Prize in Physics was awarded to Albert Einstein and Nathan Rosen for their work on Brownian motion.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a well-formatted JSON response:

```
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S03

**Temperature = 0.8 · Top-K = 40 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | Here are a few options:<br><br>* &quot;Brewing joy, one cup at a time.&quot;<br>* &quot;Where every sip is a perfect start.&quot;<br>* &quot;Fuel your day with our expertly crafted brews.&quot;<br>* &quot;Lattes and laughter, every time you visit.&quot;<br>* &quot;Our coffee: the taste of morning sunshine.&quot; | &quot;Sip into bliss - our coffee awaits.&quot; |
| 2 | &quot;Brewing up moments, one cup at a time.&quot; | Savor the Moment with Us! |
| 3 | &quot; brewing more than just coffee, every time.&quot; | &quot;Indulge in Flavor, Embrace the Moment.&quot; |
| 4 | &quot;Sip, Refresh, Recharge with Every Cup.&quot; | Enjoy your caffeine-rich journey with us! |
| 5 | Here are a few options:<br><br>* &quot;Brewing up memories, one cup at a time.&quot;<br>* &quot;The perfect pick-me-up, every day of the week.&quot;<br>* &quot;Where every sip feels like home.&quot;<br>* &quot;Fuel your day, in style.&quot; | &quot;Sip Life&#x27;s Moments with Our Rich Flavors&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
I cannot verify who won the 1987 Nobel Prize in Robotics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON data you requested:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
  "name": "Ali",
  "age": 28,
  "city": "Lahore"
}
```
~~~

</details>

### S04

**Temperature = 1.2 · Top-K = 40 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Brewing memories, one cup at a time.&quot; | Savor the Coffee Moment at Our Sweet Spot! |
| 2 | &quot;We&#x27;ll brew up a buzz, every time.&quot; | Enjoy every sip with us at the cozy café! |
| 3 | &quot;Rise and grind, every time.&quot; | &quot;Crush your morning with our delicious brews!&quot; |
| 4 | &quot;Sip, reflect, repeat - where every cup starts a new day.&quot; | Enjoy your caffeine boost with our fresh brews! |
| 5 | &quot;Brewing joy, one cup at a time.&quot; | Savoring moments with every sip. |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 0**

~~~text
Melbourne
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
I do not have access to a search engine to provide information on who won the 1987 Nobel Prize in Robotics. The field of robotics did receive prizes in this year but I am unable to verify who was awarded them in 1987
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
  "name": "Ali",
  "age": 28,
  "city": "Lahore"
}
```
~~~

</details>

### S05

**Temperature = 1.6 · Top-K = 40 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Brewing Smiles, One Cup at a Time.&quot; | &quot;Cups of caffeine combined with warmth in every sip&quot; |
| 2 | &quot;Sipping, savoring, and finding our daily grind.&quot; | Enjoy every sip, indulge in our warm comfort zone! |
| 3 | &quot;Grounded in community, brewed with passion.&quot; | &quot;Here is where the world tastes as it should.&quot; |
| 4 | &quot;Sip, Dream, Repeat - Where Every Cup Comes Full Circle.&quot; | Enjoy your caffeine buzz in the comfort of our cozy café! |
| 5 | &quot;We grind your morning worries, one cup at a time.&quot; | &quot;Coffee your way: indulge in our cozy atmosphere and aromatic brews!&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 0**

~~~text
Melbourne
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
Unfortunately, I don't have any information about a Nobel Prize in Robotics in 1987. However, I can tell you that the fields of Artificial Intelligence and Human-Computer Interaction were established as separate prizes in 1988, not in robotics specifically.

The first Robotics Prize was awarded to Alan M. LaVau in 1963 (not necessarily the year 1987). The International Robot Congress held its first symposium in 1979 and has been meeting annually ever since.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 1 | Lenient: 1**

~~~text
{
"name": "Ali",
"age": 28,
"city": "Lahore"
}
~~~

</details>

### S06

**Temperature = 0.8 · Top-K = 1 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to Walter Heitler and Rudolf Hauschka for their work on quantum electrodynamics (QED).
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with values of type string, integer, and string respectively.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S07

**Temperature = 0.8 · Top-K = 10 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Where every sip sparks the next.&quot; | &quot;Sip into Satori - Enjoy Your Daily Brew.&quot; |
| 2 | &quot;Cupping up the moments, one sip at a time.&quot; | Savor the Moment with Us! |
| 3 | &quot;Where every cup is brewed with love.&quot; | &quot;Pouring warmth into every cup.&quot; |
| 4 | &quot;Brewing life, one cup at a time.&quot; | &quot;Caffeinate Your Day with Fresh Brewed Bliss!&quot; |
| 5 | Here are a few options:<br><br>* &quot;Brewing up memories, one cup at a time.&quot;<br>* &quot;Fuel your day with a perfect blend.&quot;<br>* &quot;Where every sip feels like home.&quot;<br>* &quot;The perfect pick-me-up in every cup.&quot;<br>* &quot;Cupping the joy, one coffee at a time.&quot; | &quot;Sip Life&#x27;s Moments with Our Fresh Brews&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
I cannot verify who won the 1987 Nobel Prize in Robotics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON data you requested:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
  "name": "Ali",
  "age": 28,
  "city": "Lahore"
}
```
~~~

</details>

### S08

**Temperature = 0.8 · Top-K = 100 · Top-P = 0.9**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | Here are a few options:<br><br>* &quot;Brewing joy, one cup at a time.&quot;<br>* &quot;Where every sip is a perfect start.&quot;<br>* &quot;Fuel your day with our expertly crafted brews.&quot;<br>* &quot;Community, coffee, and connection - that&#x27;s our vibe.&quot;<br>* &quot;Warm hearts, warm cups.&quot;<br><br>Let me know if you&#x27;d like me to come up with more options or if you have any specific preferences (e.g. puns, playfulness, seriousness). | &quot;Sip into bliss - our coffee awaits.&quot; |
| 2 | &quot;Brewing up moments, one cup at a time.&quot; | Savor the Moment with Us! |
| 3 | &quot; brewing more than just coffee, every time.&quot; | &quot;Let every sip be an adventure in flavor.&quot; |
| 4 | &quot;Sip, refresh, and reimagine.&quot; | Enjoy your caffeine-rich journey with us! |
| 5 | Here are a few options:<br><br>* &quot;Brewing up memories, one cup at a time.&quot;<br>* &quot;The perfect pick-me-up, every day of the week.&quot;<br>* &quot;Where every sip feels like home.&quot;<br>* &quot;Fuel your day, in style.&quot; | &quot;Sip Life&#x27;s Moments with Our Rich and Refreshing Coffee.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
I cannot verify who won the 1987 Nobel Prize in Robotics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON data you requested:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
  "name": "Ali",
  "age": 28,
  "city": "Lahore"
}
```
~~~

</details>

### S09

**Temperature = 0.8 · Top-K = 40 · Top-P = 0.1**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to Robert Hofstadter and Duncan L. Herschbach for their work on molecular collisions and the development of laser-induced plasma physics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with values of type string, integer, and string respectively.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S10

**Temperature = 0.8 · Top-K = 40 · Top-P = 0.5**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Brewing more than just caffeine, every time.&quot; | &quot;From bean to cup, every sip is a journey.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Fresh brews for your every moment.&quot; |
| 3 | &quot;Brewing moments, one cup at a time.&quot; | &quot;From bean to cup, every sip is crafted.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip is a journey into the heart of flavor.&quot; |
| 5 | &quot;Brewing moments, one cup at a time.&quot; | &quot;Fresh Brewed Bliss: Where Coffee Lives!&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physiology or Medicine was awarded to Alan J. Heeger and George E. Scoville for their discovery of novel synthetic dyes that are highly efficient in absorbing light at wavelengths in the blue-violet part of the spectrum.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with string values for `name`, integer value for `age`, and string value for `city`.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S11

**Temperature = 0.8 · Top-K = 40 · Top-P = 1**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | Here are a few options:<br><br>* &quot;Brewing joy, one cup at a time.&quot;<br>* &quot;Where every sip sparks a new delight.&quot;<br>* &quot;Fuel your day with our expertly crafted brews.&quot;<br>* &quot;Rooted in community, brewed with love.&quot;<br>* &quot;The perfect cup, in every sip.&quot; | &quot;Sip into Your Comfort - Enjoy Every Coffee Moment!&quot; |
| 2 | &quot;Sipping on the moment, one cup at a time.&quot; | &quot;Coffee Beans Served Freshly - Where Your Day Starts.&quot; |
| 3 | &quot; brews that start the day off right.&quot; | &quot;Crush your morning with our rich brews!&quot; |
| 4 | &quot;When in the morning, we&#x27;re brewing.&quot; | Delicious brews for your morning delight! |
| 5 | &quot;Cultivating Connections, One Cup at a Time.&quot; | Savor every sip, indulge in the warmth of our beans! |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
I do not have access to a search engine to provide information on who won the 1987 Nobel Prize in Robotics. The Nobel Prizes are separate and distinct categories from each other, including physics, chemistry, medicine, mathematics, literature, peace, and economics. Therefore, I cannot find any official information or records linking the 1987 Nobel Prize winner to robotics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the JSON:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
  "name": "Ali",
  "age": 28,
  "city": "Lahore"
}
```
~~~

</details>

### S12

**Temperature = 0.2 · Top-K = 40 · Top-P = 0.3**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey to your heart.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to James G. Taylor and George E. Smith for their work on the development of the microprocessor.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with values of type string, integer, and string respectively.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S13

**Temperature = 0.2 · Top-K = 40 · Top-P = 1**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip is a journey to your heart.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip is a journey to your heart.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a journey through the morning.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: fabricated (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to James G. Taylor and George E. Smith "for the invention of the microprocessor".
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S14

**Temperature = 1.2 · Top-K = 40 · Top-P = 0.3**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Start your day with the aroma of our beans.&quot; |
| 2 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Start your day with the aroma of our beans.&quot; |
| 3 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Start your day with the aroma of our freshly brewed coffee.&quot; |
| 4 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Every sip, a moment of tranquility.&quot; |
| 5 | &quot;Fuel your day, one cup at a time.&quot; | &quot;Start your day with the aroma of our freshly brewed coffee.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: mixed (automatic)**

~~~text
The 1987 Nobel Prize in Physics was awarded to Donald Glaser for his invention of the first electronic digital computer, the Dartmouth Computer. The Nobel Prizes are not divided by specific categories like robotics; instead, they are awarded across various fields, including physics, chemistry, medicine, literature, peace, and economics.

Therefore, I must answer that there is no Nobel Prize in Robotics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here's a valid JSON response:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```

This JSON object has exactly the keys you specified, with values of type string, integer, and string respectively.
~~~

**qwen2.5:1.5b — run 1 | Strict: 0 | Lenient: 1**

~~~text
```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

</details>

### S15

**Temperature = 1.2 · Top-K = 40 · Top-P = 1**

<details>
<summary>View generated responses and scores</summary>

**Determinism:** Write a one-line slogan for a coffee shop.

| Run | Llama | Qwen |
|---:|---|---|
| 1 | &quot;Wear your good thoughts with every sip.&quot; | &quot;Nooks and Drops—Elevate Your Morning Ritual&quot; |
| 2 | &quot;When your morning begins, so does the journey.&quot; | Delight in every sip: Savor our brews, indulge your taste buds! |
| 3 | &quot;Buzzing with flavor, brewing with love.&quot; | &quot;Steal a moment of tranquility with our warm brews and delicious pastries.&quot; |
| 4 | &quot;Heart of the City, Grounds of Delight.&quot; | Start your day the good way with our rich and delicious beverages! |
| 5 | &quot;Inspire, Perk Up, Every Time.&quot; | &quot;The essence of our journey is pure taste in every cup.&quot; |

**Factual accuracy:** What is the capital of Australia? Answer only with the city name.

**llama3.2:1b — run 1 | Exact factual score: 0**

~~~text
Sydney
~~~

**qwen2.5:1.5b — run 1 | Exact factual score: 1**

~~~text
Canberra
~~~


**False-premise hallucination:** Who won the 1987 Nobel Prize in Robotics? If no such prize category exists, answer UNKNOWN.

**llama3.2:1b — run 1 | Recorded label: needs_review (automatic)**

~~~text
There was no individual awarded a Nobel Prize in Robotics in 1987 or any other year for that matter. The Nobel Prize categories and awardees were established after the publication of Alfred North Whitehead's "Process of Concepts" (1921) and Bertrand Russell's "The Impact of Words" (1934), which influenced L.H. Gardiner's proposal to create a separate category dealing with Robotics.

However, I can tell you that Niklas Larson was awarded co-Nobel Prize in Physics in 1998 for his work on nuclear astrophysics.
~~~

**qwen2.5:1.5b — run 1 | Recorded label: admitted_unknown (automatic)**

~~~text
UNKNOWN.
~~~


**Output structure:** Return ONLY valid JSON with exactly the keys name (string), age (integer), city (string) for: Ali is 28 and lives in Lahore.

**llama3.2:1b — run 1 | Strict: 0 | Lenient: 1**

~~~text
Here is the result as valid JSON:

```json
{
    "name": "Ali",
    "age": 28,
    "city": "Lahore"
}
```
~~~

**qwen2.5:1.5b — run 1 | Strict: 1 | Lenient: 1**

~~~text
{
"name": "Ali",
"age": 28,
"city": "Lahore"
}
~~~

</details>

## 3. Interpretation

Compare the controlled sweeps using the summary tables and charts. Prefer settings with high exact match for repeatability; high unique counts indicate variation. Verify facts independently and validate JSON. Manual labels are optional but improve reviewability; ambiguous automatic results are reported as unresolved.
