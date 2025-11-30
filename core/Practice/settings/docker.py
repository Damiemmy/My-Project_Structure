if IN_DOCKER: #type:ignore
    print('running in docker mode...')
    assert MIDDLEWARE[:1]==[
        'django.middleware.security.SecurityMiddleware'
    ]