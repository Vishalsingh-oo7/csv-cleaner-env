from openenv.core import HTTPEnvClient

try:
    from .models import CSVCleanAction, CSVCleanObservation, CSVCleanState
except ImportError:
    from models import CSVCleanAction, CSVCleanObservation, CSVCleanState


class CSVCleanerEnv(HTTPEnvClient):
    action_type = CSVCleanAction
    observation_type = CSVCleanObservation
    state_type = CSVCleanState
    