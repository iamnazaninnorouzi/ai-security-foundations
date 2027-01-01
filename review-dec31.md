# Review — Dec 31

Block 0 score: 10/12

Weakest concepts:
- Filtering rows with a True/False series
- Splitting an empty string returns [""]

Prediction check:
- I predicted urgency + authority would be the strongest co-occurrence, and it was 2.

Deliberate error:
- Changing sep=";" to sep="," produced wrong combination columns without an error.

Validator:
- It catches duplicate ids, tactic values outside 0/1, and payment channels outside the allowed set.
- It cannot catch a missed tactic or a misunderstood narrative coded as 0.

In my own words:
- Binary tactic columns turn each narrative into measurable 0/1 variables.
- A fixed seed makes random sampling reproducible.
- A pre-generated replacement queue prevents manual selection and selection bias.