from .. import g
from ..events import Death
from ..entity_tools import get_name
from ..tags import PendingDeletion
from .. import colors


def report_death(death: Death):
    g.message_log.log(f'The {get_name(death.entity)} dies!', *colors.messages.ENTITY_DIED)
    

def add_deletion_tag(death: Death):
    death.entity.tags.add(PendingDeletion)