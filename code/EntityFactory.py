from code.Background import Background
from code.Const import WINDOW_WIDTH, WINDOW_HEIGHT
from code.Bird import Bird
from code.Pipe import Pipe


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position = (0,0)):
        match entity_name:
            case '1':
                list_bg = []
                for i in range(5):
                    list_bg.append(Background(f'{i+1}', (0,0)))
                    list_bg.append(Background(f'{i+1}', (WINDOW_WIDTH, 0)))
                return list_bg
            case 'bird':
                return Bird(position)

            case 'pipe_top':
                return Pipe('pipe_top', position)

            case 'pipe_bottom':
                return Pipe('pipe_bottom', position)