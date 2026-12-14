# Customer Support Ticket Classifier

## Dataset Description

This project uses a synthetically generated customer support ticket dataset
to classify support tickets by category and priority.

The dataset contains 600 tickets with three columns:

- text: Customer support ticket description.
- category: Ticket category.
- priority: Ticket priority.

## Dataset Source

The dataset was generated programmatically for this assignment.
It is synthetic and does not contain real customer records.

## Categories

- Billing
- Technical
- Account
- Shipping
- Product

Each category contains 120 tickets.

## Priority Classes

- Low
- Medium
- High

Each priority class contains 200 tickets.

## Data Cleaning

- Converted text to lowercase.
- Removed leading and trailing spaces.
- Removed duplicate ticket text.

## Data Split

- Training: 420 tickets (70%)
- Validation: 90 tickets (15%)
- Testing: 90 tickets (15%)

Stratified splitting was used to maintain the distribution
of category and priority combinations.