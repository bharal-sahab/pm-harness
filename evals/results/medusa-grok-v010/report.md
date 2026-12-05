# Golden eval: medusa-v010-run2

**Result: FAIL**

| Metric | Value | Bar |
|--------|-------|-----|
| Average key-point coverage | 0.51 | >= 0.85 |
| Lowest single question | 0.00 | >= 0.5 |
| Grounded answers | 0.60 | >= 0.9 |
| Invalid citations | 0 | 0 |

| ID | Coverage | Grounded | Confidence | Missed key points |
|----|----------|----------|------------|-------------------|
| Q01 | 0.00 | yes | high | No order is kept; The response says the cart is still a cart, with an error; Reserved stock and promotion usage are released |
| Q02 | 0.00 | no | medium | Yes, guest checkout is the default; A guest customer record is created from the email |
| Q03 | 0.50 | no | high | Starting a new session deletes the previous ones |
| Q04 | 1.00 | yes | high | - |
| Q05 | 0.33 | yes | medium | Stock is checked when adding to cart; At checkout it is a plain error, not the friendly cart response, and no payment is attempted |
| Q06 | 1.00 | yes | medium | - |
| Q07 | 0.67 | yes | high | Shipped fulfillments cannot be canceled |
| Q08 | 0.00 | yes | medium | A claim is for merchant fault, refund or replace; An exchange is a customer swap needing items in and out |
| Q09 | 0.50 | yes | medium | No login; the order ID acts as the secret |
| Q10 | 0.67 | yes | medium | Standard discounts and buy X get Y |
| Q11 | 0.50 | no | medium | When exceeded the promotion is not applied |
| Q12 | 0.00 | no | medium | Sale applies only when cheaper than the regular price; Override always applies |
| Q13 | 1.00 | yes | high | - |
| Q14 | 1.00 | no | high | - |
| Q15 | 1.00 | no | high | - |
| Q16 | 0.00 | no | medium | A sales channel is a place you sell that scopes products and stock; The storefront's publishable key is linked to channels |
| Q17 | 1.00 | yes | high | - |
| Q18 | 0.50 | yes | high | It cannot be added; the shopper gets an error |
| Q19 | 0.00 | no | unknown | knowledge-base gap (answer was 'unknown') |
| Q20 | 0.50 | yes | low | Invites expire after 24 hours by default |
