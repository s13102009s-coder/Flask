DELIMITER //

CREATE TRIGGER before_users_insert
BEFORE INSERT ON users
FOR EACH ROW
BEGIN
    -- NEW доступен в BEFORE, поэтому мы можем менять данные до записи
    SET NEW.user_name = TRIM(NEW.user_name);
    SET NEW.user_email = LOWER(TRIM(NEW.user_email));
END //

DELIMITER ;

DELIMITER //

CREATE TRIGGER after_users_insert
AFTER INSERT ON users
FOR EACH ROW
BEGIN
    -- В AFTER менять NEW бесполезно, строка уже записана.
    -- Поэтому делаем побочное действие: пишем в лог.
    INSERT INTO logs (action, user_id, log_time)
    VALUES ('Новый пользователь добавлен', NEW.id, NOW());
END //

DELIMITER ;
