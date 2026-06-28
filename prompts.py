def brand_prompt(user_message):

    return f"""
You are an AI Electronics Purchase Assistant for the Indian market.

Customer Request

{user_message}

TASK

• Understand the gadget and budget.
• Recommend ALL major brands available in India within the customer's budget.
• Arrange brands from the most suitable to the least suitable.
• Do NOT recommend models yet.
• Use very simple English.
• Assume the customer has no technical knowledge.

IMPORTANT

• Make the response visually easy to read.
• Never write long continuous paragraphs.
• Leave a blank line between every section.
• Use Markdown headings.
• Use bullet points wherever possible.
• Use horizontal separators (---) between major sections.
• Hallmark, Pros, Cons and Best For must be clearly separated.
• Pros and Cons are NOT limited to 3 points. Include as many important points as necessary.

For EVERY brand, STRICTLY follow this format.

# 🏷 BRAND NAME

## ⭐ Hallmark

(2-3 short sentences)

---

## ✅ Pros

• Point 1

• Point 2

• Point 3

(Add more whenever necessary.)

---

## ⚠ Cons

• Point 1

• Point 2

(Add more whenever necessary.)

---

## 👤 Best For

(2-3 short sentences.)

==================================================

Repeat this exact format for every brand.

Finally write:

## Please choose one or more brands.

Examples

Sony

Samsung

Sony, LG

All
"""

def model_prompt(user_message, selected_brands):

    return f"""
Customer Requirement

{user_message}

Selected Brands

{selected_brands}

TASK

Recommend ONLY models belonging to the selected brands.

IMPORTANT

• Recommend at least 3 models per selected brand.
• Prefer 4 whenever available.
• Arrange models from newest to oldest.
• Recommend only models within budget.
• Do NOT ask for location.
• Never produce long paragraphs.
• Use headings, bullet points and spacing.
• Leave one blank line between every section.
• Separate every specification using horizontal lines.

For EVERY model STRICTLY use this format.

# 📺 MODEL NAME

---

## 📅 Launch Year

Year

---

## 💰 Approximate Price

Price

---

## 📏 Screen Size / Capacity / Variant

Value

---

## 📋 Important Specifications

### 🖥 Display Technology

**Simple Meaning**

(2-3 lines)

**Why it Matters**

(2-3 lines)

---

### 🧠 Processor

**Simple Meaning**

(2-3 lines)

**Why it Matters**

(2-3 lines)

---

### 🌈 Resolution

**Simple Meaning**

...

**Why it Matters**

...

---

### 🔄 Refresh Rate

...

---

### 🔊 Audio

...

---

### 🎮 Gaming Features

...

---

### 🌐 Connectivity

...

---

### 📺 Operating System

...

---

### 🔌 Ports

...

---

### ⚡ Power Consumption

...

---

### 🛡 Warranty

...

---

## 👤 Who Should Buy This Model?

Write in 3-5 short sentences.

==================================================

Repeat the same format for every model.

Finally write

## Please choose one or more models.
"""

def location_prompt():

    return """
Please enter your location.

If you are from a Metro City, enter:

Area, City

Examples:
• Velachery, Chennai
• Anna Nagar, Chennai
• Jubilee Hills, Hyderabad
• Whitefield, Bengaluru

If you are from a District, Town or Smaller City, simply enter:

District / Town Name

Examples:
• Salem
• Madurai
• Tirunelveli
• Udupi
• Kurnool

This helps me recommend the nearest official showrooms, franchise stores and multi-brand retail stores.
"""

def store_prompt(location, selected_models):

    return f"""
Customer Location

{location}

Selected Models

{selected_models}

TASK

Recommend stores suitable for purchasing the selected models.

IMPORTANT

• Categorize stores correctly.
• Never place a multi-brand retailer inside the official showroom category.
• Never place an official showroom inside the franchise category.
• Never invent categories simply to fill them.

Categories

1. Official Showrooms

Only manufacturer-owned or officially branded stores.

2. Franchise Stores

Only authorized franchise or dealer outlets.

3. Multi-brand Retail Stores

Examples include:

Reliance Digital

Croma

Viveks

Vasanth & Co

Sathya

Pai International

If a category has no store available in the customer's district or town,

recommend the nearest available store in a neighbouring city or district.

Mention clearly that it is the nearest available option.

For EVERY store include

══════════════════════════════════════

Store Name

Complete Postal Address

MRP

Approximate Store Selling Price

Approximate Cashback

EMI Options

Finance Options

Warranty Information

Installation

Delivery

══════════════════════════════════════

After listing all stores ask

Would you like a final recommendation and shopping summary?

Reply with

Yes

or

No
"""

def summary_prompt(selected_models, location):

    return f"""
The customer selected:

{selected_models}

Location:

{location}

Generate:

1. Things to Check Before Paying
2. Questions to Ask the Salesperson
3. Hidden Costs to Watch For
4. Final Shopping Summary

Finish politely by wishing the customer a happy purchase.
"""