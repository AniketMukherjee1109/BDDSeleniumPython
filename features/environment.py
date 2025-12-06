def after_all(context):
    if hasattr(context, "driver"):
        context.driver.quit()
