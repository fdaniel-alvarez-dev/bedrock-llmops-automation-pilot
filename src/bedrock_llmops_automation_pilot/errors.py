class AppError(Exception):
    """Base application error."""


class BadRequest(AppError):
    pass


class DependencyError(AppError):
    pass

