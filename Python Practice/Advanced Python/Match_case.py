def https_status(status):
    match status:
        case 200:
            return "ok"
        case 404:
            return "not found"
        case 500:
            return "Internal server error"
        case _:
            return "Unknown error"
        