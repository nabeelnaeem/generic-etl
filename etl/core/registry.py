EXTRACTORS = {}
TRANSFORMS = {}
LOADERS = {}


def register_extractor(name):
    def deco(cls):
        EXTRACTORS[name] = cls
        return cls
    return deco


def register_transform(name):
    def deco(func):
        TRANSFORMS[name] = func
        return func
    return deco


def register_loader(name):
    def deco(cls):
        LOADERS[name] = cls
        return cls
    return deco
