from __future__ import annotations

import logging
import random
from typing import TYPE_CHECKING, List, Optional

from .nts import NTs
from .simulation import cell_actions, cell_factory

if TYPE_CHECKING:
    from .world import World

class Cell():
    '''管理单个细胞'''
    
    def __init__(self, x: float, y: float, gene_DNA: str, NTs: 'NTs', world: 'World'):
        self.logger = logging.getLogger("fauna.cell")
        self.x = x
        self.y = y
        self.channel = 0
        self.gene_DNA = gene_DNA
        self.gene_RNA: List[str] = []  # RNA 序列
        self.transcripted_flag = False
        self.transcript()
        
        self.ribosome = 0

        self.NTs = NTs
        self.world = world
        self.dead = False
        self.age_ticks = 0
        self.direction: Optional[str] = random.choice(['w', 'a', 's', 'd'])
        
        
    
    @classmethod
    def initialize_cells(cls, NTs : 'NTs', world: 'World') -> List['Cell']:
        '''初始化细胞'''
        return cell_factory.build_initial_cells(cls, NTs, world)
    
    @classmethod
    def create_cell_from_DNA(cls, gene_DNA: str, x: int, y: int, NTs: 'NTs', world: 'World', ribosome = 0, channel = 0) -> 'Cell':
        '''通过DNA创建细胞'''
        return cell_factory.create_cell_from_dna(cls, gene_DNA, x, y, NTs, world, ribosome, channel)
    
    def transcript(self):
        """将 DNA 转录为当前 RNA 指令序列。"""
        cell_factory.transcribe_cell(self)
    
    def move(self,direction: str) -> bool:
        '''细胞移动一步，撞墙或超出边界则停止移动但仍消耗移动次数
        Returns:
            bool: 是否成功移动到新位置
        '''
        return cell_actions.move(self, direction)

    def change_number(self, command: str) -> None:
        cell_actions.change_number(self, command)
    
    def reproduce(self) -> bool:
        '''细胞自我复制，找不到空位则繁殖失败但仍消耗繁殖次数
        Returns:
            bool: 是否成功繁殖
        '''
        return cell_actions.reproduce(self)
        
        
    
    def die(self, reason: str) -> None:
        cell_actions.die(self, reason)

    def kill(self) -> bool:
        return cell_actions.kill_front_cell(self)

    def jump_forward(self, command: str) -> None:
        """'[' 指令: 若当前 (x,y) 的当前 channel 值为 0 则跳转, 否则 ribosome+1"""
        cell_actions.jump_forward(self, command)
        return

    def jump_backward(self, command: str) -> None:
        "']' 指令: 若当前 (x,y) 的当前 channel 值 > 0 则跳转, 否则 ribosome+1"
        cell_actions.jump_backward(self, command)
        return
    
    def change_channel(self, command: str) -> None:
        cell_actions.change_channel(self, command)
            
    def move_ribosome(self, position: str = 'forward') -> None:
        cell_actions.move_ribosome(self, position)
    
    def do_RNA(self) -> None:
        """执行当前 RNA 指令；`.` 的语义是击杀正前方细胞。"""
        from .simulation.rna_executor import execute_rna

        execute_rna(self)
      
    def check_death(self) -> None:
        """按上/下/左/右四邻格计数，达到 death_neighbor_threshold 则死亡。"""
        cell_actions.check_death(self)
            
        
    def lock(self):
        "进入无敌状态"
        cell_actions.lock(self)
        
    def unlock(self):
        "退出无敌状态"
        cell_actions.unlock(self)
        
    def act(self) -> None:
        '''细胞行为'''
        cell_actions.act(self)
