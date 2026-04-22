def calculate_ticket_price(seats, timing, is_weekend):
    
    # Price for each seat type
    prices = {
        "VIP": 500,
        "REGULAR": 300,
        "ECONOMY": 150
    }

    # Timing multipliers
    timing_mult = {
        "morning": 0.8,
        "afternoon": 1,
        "evening": 1.2,
        "night": 1.5
    }

    # Filter valid seats
    valid_prices = []
    for seat in seats:
        if seat in prices:
            valid_prices.append(prices[seat])

    # If no valid seats
    if len(valid_prices) == 0:
        return "No valid booking"

    # Step 1: Base total
    base_total = sum(valid_prices)

    # Step 2: Apply timing multiplier
    timing_total = base_total * timing_mult[timing]

    # Step 3: Weekend surcharge (10%)
    if is_weekend:
        timing_total += timing_total * 0.10

    # Step 4: Bulk discount (15% if >=5 seats)
    discount = 0
    if len(valid_prices) >= 5:
        discount = timing_total * 0.15
        timing_total -= discount

    # Step 5: Booking fee
    booking_fee = 50 * len(valid_prices)

    subtotal = timing_total + booking_fee

    # Step 6: GST (12%)
    tax = subtotal * 0.12

    # Step 7: Final amount
    final_amount = round(subtotal + tax)

    return {
        "base_total": base_total,
        "timing_adjustment": round(timing_total),
        "discount": round(discount),
        "tax": round(tax),
        "final_amount": final_amount
    }


# 🔽 TEST THE FUNCTION
if __name__ == "__main__":
    seats = ["VIP", "REGULAR", "VIP"]
    timing = "evening"
    is_weekend = True

    result = calculate_ticket_price(seats, timing, is_weekend)
    print(result)