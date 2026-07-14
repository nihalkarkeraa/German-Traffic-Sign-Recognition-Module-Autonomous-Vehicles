def get_decision(sign, speed, weather):

    recommendation = ""
    action = ""

    # Speed Limit Signs
    if "Speed limit" in sign:

        limit = int(
            sign.split("(")[1]
                .replace("km/h)", "")
        )

        if weather == "Rainy":
            limit -= 5

        elif weather == "Foggy":
            limit -= 10

        elif weather == "Snowy":
            limit -= 15

        if speed > limit:

            action = "Reduce Speed"

            recommendation = (
                f"Current Speed: {speed} km/h\n"
                f"Recommended Speed: {limit} km/h"
            )

        else:

            action = "Maintain Speed"

            recommendation = (
                f"Current Speed is within limit."
            )

    # Stop Sign
    elif sign == "Stop":

        action = "Stop Vehicle"

        recommendation = (
            "Bring vehicle to complete stop."
        )

    # No Entry
    elif sign == "No entry":

        action = "Do Not Proceed"

        recommendation = (
            "Road access prohibited."
        )

    # Children Crossing
    elif sign == "Children crossing":

        action = "Proceed With Extreme Caution"

        recommendation = (
            "Reduce speed to 20 km/h."
        )

    # Pedestrians
    elif sign == "Pedestrians":

        action = "Watch For Pedestrians"

        recommendation = (
            "Reduce speed and prepare to stop."
        )

    # Slippery Road
    elif sign == "Slippery road":

        action = "Reduce Speed"

        recommendation = (
            "Road traction may be reduced."
        )

    else:

        action = "Observe Sign"

        recommendation = (
            "Follow traffic regulations."
        )

    return {
        "action": action,
        "recommendation": recommendation
    }