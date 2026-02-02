from cards import BASE_DECK
import random
import copy
import asyncio

class Game:
    def __init__(self):
        self.deck = list(BASE_DECK.values()) * 6
    def game_start(self):
        while len(self.deck) > 9:
            self.deal()
        print('Колода кончилась')
    def deal(self):


        self.player_cards = []
        self.dealer_cards = []
        for i in range(2):
            self.player_cards.append(self.deck.pop(random.randrange(len(self.deck)))) # тут дернет ключ из словаря (ключ словаря это название карты)
            self.dealer_cards.append(self.deck.pop(random.randrange(len(self.deck))))

        self.dealer_first_card = self.dealer_cards[0]
        self.dealer_second_card = self.dealer_cards[1]

        # Game.visible_score(self)

        print(f'👉 Ваши карты', end= ' ')
        for i in self.player_cards:
            print(i['code'], end = ' ')
        print(f'📌 Карты дилера: {self.dealer_first_card['code']} Неизвестно ')

        while True:
            if self.visible_score()['player_points'] == 21:
                while self.final_score()['dealer_points']<17:
                    self.dealer_cards.append(self.deck.pop(random.randrange(len(self.deck))))
                    print(f'🔎 Добрал: {self.dealer_cards[-1]['code']}')
                    break
            print('Выбери действие: 0 - стоп, 1 - добрать')
            if self.action(int(input())):
                print('👉 Ваши карты:')
                for i in range(len(self.player_cards)):
                    print(self.player_cards[i]['code'], end = ' ')
                if self.visible_score()['player_points']>21:
                    print('🔴 Перебор! Вы проиграли')
                    break
            else:
                print(f'✅ Вы выбрали остановиться. Вскрываем карты дилера: {self.dealer_first_card['code']} {self.dealer_second_card['code']}')


                while self.final_score()['dealer_points']<17:
                    self.dealer_cards.append(self.deck.pop(random.randrange(len(self.deck))))
                    print(f'🔎 Добрал: {self.dealer_cards[-1]['code']}')


                print('⚡ Дилер добрал до 17 или больше. Конечный счет:')
                break

        if self.final_score()['player_points'] > self.final_score()['dealer_points']:
            print(f'🟢 Вы выиграли! У вас: {self.final_score()['player_points']}, а у Дилера: {self.final_score()['dealer_points']}', end = '\n\n')

        if self.final_score()['player_points'] == self.final_score()['dealer_points']:
            print(f'🟡 Ничья! У вас: {self.final_score()['player_points']}, а у Дилера: {self.final_score()['dealer_points']}', end = '\n\n')
        
        if self.final_score()['player_points'] < self.final_score()['dealer_points'] and self.final_score()['dealer_points'] <= 21:
            print(f'🔴 Вы проиграли! У вас: {self.final_score()['player_points']}, а у Дилера: {self.final_score()['dealer_points']}', end = '\n\n')

        if self.final_score()['player_points'] <= 21  and self.final_score()['dealer_points'] > 21:
            print(f'🟢 Вы выиграли! У вас: {self.final_score()['player_points']}, а у Дилера: {self.final_score()['dealer_points']}', end = '\n\n')

    def hand_value(self,cards):
        total = 0
        aces = 0
        for card in cards:
            pts = card['points']
            if pts == {1,11}:
                aces = aces + 1
                total = total + 1
            else:
                total = total + next(iter(pts)) # вернет только если множество из одного числа, потому что другой случай мы рассмотрели уже
        for i in range(aces): # ВСЕ ТУЗЫ СЧИТАЕМ КАК 1 И ПОТОМ ДОКИДЫВАЕМ 10 ЕСЛИ ДЕЛАЕМ ИХ 11
            if total + 10 <=21:  # ТОГДА ОБЩЕЕ КОЛИЧЕСТВО (В КОТОРОМ УЖЕ 1 есть как туз) добавляем еще 10 чтобы трансформировать в 11
                # НО ТОЛЬКО ЕСЛИ при переводе не будет перебора
                total = total + 10 # теперь туз из 1 превратился в 11
        return total
    
    def visible_score(self):
        player_points = self.hand_value(self.player_cards)
        dealer_first_card_points = self.hand_value([self.dealer_first_card])
        # print({'player_points': player_points,
        #         'dealer_points': dealer_first_card_points})
        return {'player_points': player_points,
                'dealer_points': dealer_first_card_points}
    
    def final_score(self):
        player_points = self.hand_value(self.player_cards)
        dealer_points = self.hand_value(self.dealer_cards)
        # print({'player_points': player_points,
        #         'dealer_points': dealer_points})
        return ({'player_points': player_points,
                'dealer_points': dealer_points})

    def action(self, option):
        if option == 0:
            return False
        if option == 1:
            self.player_cards.append(self.deck.pop(random.randrange(len(self.deck))))
            return True

            
game = Game()
game.game_start()
