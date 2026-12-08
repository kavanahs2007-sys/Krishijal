def get_irrigation_advice(crop, soil, temperature, rainfall):

    if rainfall >= 10:
        advice = (
            "Rainfall is expected. Check soil moisture "
            "before deciding on irrigation."
        )

    elif temperature >= 35 and rainfall < 2:
        advice = (
            "Hot and dry conditions. Monitor soil moisture "
            "and crop condition."
        )

    elif rainfall < 2:
        advice = (
            "Little rainfall is expected. Check soil moisture "
            "before irrigation."
        )

    else:
        advice = (
            "Weather conditions appear moderate. "
            "Monitor crop water needs."
        )

    return {
        "crop": crop,
        "soil": soil,
        "temperature": temperature,
        "rainfall": rainfall,
        "recommendation": advice
    }
