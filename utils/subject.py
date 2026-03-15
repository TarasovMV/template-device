import _thread

class Subject:
    """
    Класс Subject реализует паттерн наблюдатель (Observer).
    Позволяет организовать передачу данных между потоками через механизм подписки и оповещения.
    
    Пример использования:
    ```
    # Создание экземпляра Subject
    led_status = Subject(initial_value=False)
    
    # Подписка на изменения
    def on_led_change(new_value):
        print(f"LED status changed to: {new_value}")
    
    led_status.subscribe(on_led_change)
    
    # Изменение значения (вызовет оповещение всех подписчиков)
    led_status.set_value(True)
    ```
    """
    
    def __init__(self, initial_value=None):
        """
        Инициализация объекта Subject с начальным значением.
        
        Args:
            initial_value: Начальное значение (любой тип)
        """
        self._value = initial_value
        self._observers = []
        self._lock = _thread.allocate_lock()
    
    def subscribe(self, observer):
        """
        Подписка наблюдателя на изменения.
        
        Args:
            observer: Функция обратного вызова, которая будет вызвана при изменении значения.
                     Функция должна принимать один аргумент - новое значение.
        """
        with self._lock:
            if observer not in self._observers:
                self._observers.append(observer)
    
    def unsubscribe(self, observer):
        """
        Отписка наблюдателя от изменений.
        
        Args:
            observer: Функция обратного вызова, которая была ранее подписана.
        """
        with self._lock:
            if observer in self._observers:
                self._observers.remove(observer)
    
    def set_value(self, value):
        """
        Установка нового значения и оповещение всех подписчиков.
        
        Args:
            value: Новое значение (любой тип)
        """
        with self._lock:
            old_value = self._value
            self._value = value
            observers = self._observers.copy()
        
        # Вызываем наблюдателей вне блокировки, чтобы избежать взаимоблокировок
        if old_value != value:
            for observer in observers:
                try:
                    observer(value)
                except Exception as e:
                    print(f"Error notifying observer: {e}")
    
    def get_value(self):
        """
        Получение текущего значения.
        
        Returns:
            Текущее значение
        """
        with self._lock:
            return self._value