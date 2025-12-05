# src/bot/loader.py
import importlib
import pkgutil
import logging

logger = logging.getLogger(__name__)

class ModuleLoader:
    def __init__(self, dispatcher, cfg):
        self.dp = dispatcher
        self.cfg = cfg

    def load_all(self, package_root: str):
        """
        package_root: 'bot.modules'
        Загружает все подпакеты и вызывает в них функцию setup(dp, cfg)
        """
        pkg = importlib.import_module(package_root)
        prefix = pkg.__name__ + "."
        for finder, name, ispkg in pkgutil.iter_modules(pkg.__path__, prefix):
            try:
                mod = importlib.import_module(name)
                if hasattr(mod, "setup"):
                    mod.setup(self.dp, self.cfg)
                    logger.info("Loaded module %s", name)
                elif hasattr(mod, "register"):
                    mod.register(self.dp, self.cfg)
                    logger.info("Registered module %s", name)
                else:
                    logger.warning("Module %s has no setup/register function", name)
            except Exception as e:
                logger.exception("Failed to load module %s: %s", name, e)
