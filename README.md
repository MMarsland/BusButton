# 🚌 Bus Button (OC Transpo)

A small Raspberry Pi project I built to answer one very important daily question without wasting precious time:

> **“Do I need to sprint for the bus, or can I stay inside a bit longer?”**

Instead of risking missing the bus by wasiting time looking up when the next one was coming, I built a  **physical button by my front door** . When pressed, it would query **OC Transpo’s API** and  **beep the number of minutes until the next #2 bus arrived** .

* Few beeps → panic, grab shoes, run
* Many beeps → relax, wait inside in the warm

Simple, fast, and perfectly effective.

---

## ✨ How It Works

1. A **button** mounted near the door is pressed
2. The Raspberry Pi calls **OC Transpo’s public API**
3. It retrieves the **next arrival time** for a specific stop and route
4. The system:
   * **Beeps once per minute until arrival**
   * **Blinks an LED the same number of times**

---

## 🔧 Hardware Used

* Raspberry Pi
* Button
* LED
* Buzzer
* Pretty pink cardboard box to put it all in

All components were wired directly to the Pi’s GPIO pins and housed in a compact box.

📸 *Photos of the hardware setup and enclosure can be found in the repo (and may be added to this README later).*

---

## 🧠 Software Overview

The project is written in **Python** and uses:

* [`gpiozero`](https://gpiozero.readthedocs.io/) for GPIO handling
* `requests` for HTTP calls
* **OC Transpo’s API** to fetch real-time bus data

### Core Logic

* Press button → block until input
* Call OC Transpo’s `GetNextTripsForStop` endpoint
* Extract the next trip’s `AdjustedScheduleTime`
* Beep & blink **once per minute**

If the API call fails, the buzzer emits a long error beep.

---

## 📡 OC Transpo API

This project uses the OC Transpo REST API:

**Endpoint used:**

<pre class="overflow-visible! px-0!" data-start="1962" data-end="1989"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>GetNextTripsForStop</span><span>
</span></span></code></div></div></pre>

**Inputs:**

* App ID
* API Key
* Stop number
* Route number

**Output used:**

* `AdjustedScheduleTime` (minutes until arrival)

You’ll need to request your own API credentials from OC Transpo and store them in an `env.py` file:

<pre class="overflow-visible! px-0!" data-start="2220" data-end="2279"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-python"><span><span>appID = </span><span>"YOUR_APP_ID"</span><span>
apiKey = </span><span>"YOUR_API_KEY"</span><span>
</span></span></code></div></div></pre>

---

## ▶️ Running the Project

1. Install dependencies:

<pre class="overflow-visible! px-0!" data-start="2338" data-end="2379"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install requests gpiozero
</span></span></code></div></div></pre>

2. Wire up the button, LED, and buzzer to GPIO pins
3. Add your API credentials to `env.py`
4. Run:

<pre class="overflow-visible! px-0!" data-start="2483" data-end="2515"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python bus_button.py
</span></span></code></div></div></pre>

Press the button and listen carefully 👂
