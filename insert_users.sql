-- 插入 10 个用户到 users 表
-- 表结构: id, username, email, password_hash, is_admin, created_at

INSERT INTO users (id, username, email, password_hash, is_admin, created_at) VALUES
(1, 'alice_chen', 'alice@example.com', 'hashed_pw_alice_123', false, NOW()),
(2, 'bob_wang', 'bob@example.com', 'hashed_pw_bob_456', false, NOW()),
(3, 'carol_li', 'carol@example.com', 'hashed_pw_carol_789', false, NOW()),
(4, 'david_zhang', 'david@example.com', 'hashed_pw_david_101', false, NOW()),
(5, 'emma_liu', 'emma@example.com', 'hashed_pw_emma_202', false, NOW()),
(6, 'frank_wu', 'frank@example.com', 'hashed_pw_frank_303', false, NOW()),
(7, 'grace_huang', 'grace@example.com', 'hashed_pw_grace_404', false, NOW()),
(8, 'henry_zhao', 'henry@example.com', 'hashed_pw_henry_505', false, NOW()),
(9, 'iris_sun', 'iris@example.com', 'hashed_pw_iris_606', false, NOW()),
(10, 'admin_jack', 'jack@example.com', 'hashed_pw_admin_999', true, NOW());
