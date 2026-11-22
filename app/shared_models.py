"""CyModelHub integration for this Tool’s model catalogue."""
from cytools_core.model_assets import ModelAssets, discovered, package

assets = ModelAssets()


from cytools_core.model_assets import present


def detect_local_models():
    from storyboard import imagemodels
    found = set()
    for model in imagemodels.catalog().values():
        root = imagemodels.directory(model)
        for file in package(model['name'], model['files'])['files']:
            if present(root, [file]):
                found.add(str((root/file['path']).resolve()))
    return [{'path': path, 'verify': 'hashes'} for path in sorted(found)]
