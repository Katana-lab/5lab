from flask import Blueprint, jsonify, request
from db.mysql import get_connection

procedure_bp = Blueprint("procedures", __name__)

@procedure_bp.route("/procedures/insert-user", methods=["POST"])
def insert_user_procedure():
    """Виклик процедури InsertNewUser"""
    data = request.json
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    
    if not all([username, email, password]):
        return jsonify({"error": "Missing required fields"}), 400
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.callproc('InsertNewUser', (username, email, password))
        
        # Отримуємо результат
        result = None
        if cursor.stored_results():
            for stored_result in cursor.stored_results():
                result = stored_result.fetchone()
                break
        
        conn.commit()
        
        if result:
            return jsonify({"status": "success", "message": result[0]})
        else:
            return jsonify({"status": "success", "message": "User created"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/add-tag-to-story", methods=["POST"])
def add_tag_to_story_procedure():
    """Виклик процедури AddTagToStory"""
    data = request.json
    username = data.get("username")
    story_id = data.get("story_id")
    tag_name = data.get("tag_name")
    
    if not all([username, story_id, tag_name]):
        return jsonify({"error": "Missing required fields"}), 400
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.callproc('AddTagToStory', (username, story_id, tag_name))
        
        # Отримуємо результат
        result = None
        if cursor.stored_results():
            for stored_result in cursor.stored_results():
                result = stored_result.fetchone()
                break
        
        conn.commit()
        
        if result:
            return jsonify({"status": "success", "message": result[0]})
        else:
            return jsonify({"status": "success", "message": "Tag added to story"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/insert-noname-tags", methods=["POST"])
def insert_noname_tags_procedure():
    """Виклик процедури InsertNonameTags"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.callproc('InsertNonameTags')
        
        # Отримуємо результат
        result = None
        if cursor.stored_results():
            for stored_result in cursor.stored_results():
                result = stored_result.fetchone()
                break
        
        conn.commit()
        
        if result:
            return jsonify({"status": "success", "message": result[0]})
        else:
            return jsonify({"status": "success", "message": "Noname tags inserted"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/story-stats", methods=["GET"])
def get_story_stats_procedure():
    """Виклик процедури ShowStoryStats"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.callproc('ShowStoryStats')
        
        # Отримуємо результат
        results = []
        if cursor.stored_results():
            for stored_result in cursor.stored_results():
                results = stored_result.fetchall()
                columns = [desc[0] for desc in stored_result.description]
                break
        
        if results:
            # Конвертуємо в список словників
            data = []
            for row in results:
                data.append(dict(zip(columns, row)))
            return jsonify({"status": "success", "data": data})
        else:
            return jsonify({"error": "No stats available"}), 404
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/distribute-stories", methods=["POST"])
def distribute_stories_procedure():
    """Виклик процедури DistributeStories"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.callproc('DistributeStories')
        
        # Отримуємо результат
        results = []
        if cursor.stored_results():
            for stored_result in cursor.stored_results():
                results = stored_result.fetchall()
                columns = [desc[0] for desc in stored_result.description]
                break
        
        conn.commit()
        
        if results:
            # Конвертуємо в список словників
            data = []
            for row in results:
                data.append(dict(zip(columns, row)))
            return jsonify({"status": "success", "data": data})
        else:
            return jsonify({"error": "No results returned"}), 404
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/test-functions", methods=["GET"])
def test_functions():
    """Тестування функцій"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Тестуємо функції
        cursor.execute("SELECT GetStoryCount() AS total_stories")
        total = cursor.fetchone()
        
        cursor.execute("SELECT GetAverageStoriesPerUser() AS avg_stories")
        avg = cursor.fetchone()
        
        return jsonify({
            "status": "success",
            "total_stories": total[0] if total else 0,
            "avg_stories_per_user": float(avg[0]) if avg else 0
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()

@procedure_bp.route("/procedures/function-stats", methods=["GET"])
def get_function_stats():
    """Виклик функції GetColumnStats через процедуру"""
    stat_type = request.args.get('stat', 'COUNT')
    
    # Дозволені значення
    allowed_stats = ['MAX', 'MIN', 'SUM', 'AVG', 'COUNT']
    if stat_type.upper() not in allowed_stats:
        return jsonify({
            "error": f"Invalid stat type. Allowed: {', '.join(allowed_stats)}",
            "received": stat_type
        }), 400
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Простий виклик функції
        cursor.execute("SELECT GetStoryColumnStats(%s)", (stat_type.upper(),))
        result = cursor.fetchone()
        
        if result:
            return jsonify({
                "status": "success",
                "stat_type": stat_type.upper(),
                "result": float(result[0]) if result[0] else 0,
                "function": "GetStoryColumnStats",
                "table": "Stories",
                "column": "story_id"
            })
        else:
            return jsonify({"error": "No result returned"}), 404
        
    except Exception as e:
        return jsonify({
            "error": str(e),
            "message": "Помилка при виклику функції"
        }), 500
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

@procedure_bp.route("/procedures/test-triggers", methods=["GET"])
def test_triggers():
    """Тестування тригерів"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        test_results = []
        
        # 1. Тестуємо тригер email валідації
        try:
            cursor.execute("""
                INSERT INTO Users (username, email, password_hash) 
                VALUES ('test1', 'invalid-email', 'pass123')
            """)
            test_results.append({"test": "Email validation", "status": "FAILED"})
        except Exception as e:
            if "Invalid email format" in str(e):
                test_results.append({"test": "Email validation", "status": "PASSED"})
            else:
                test_results.append({"test": "Email validation", "status": f"Error: {str(e)[:50]}"})
        finally:
            conn.rollback()
        
        # 2. Тестуємо тригер для налаштувань
        try:
            cursor.execute("""
                INSERT INTO User_Settings (user_id, setting_key, setting_value) 
                VALUES (999, 'test', 'value')
            """)
            test_results.append({"test": "User settings validation", "status": "FAILED"})
        except Exception as e:
            if "User does not exist" in str(e):
                test_results.append({"test": "User settings validation", "status": "PASSED"})
            else:
                test_results.append({"test": "User settings validation", "status": f"Error: {str(e)[:50]}"})
        finally:
            conn.rollback()
        
        # 3. Тестуємо тригер видалення коментарів
        try:
            # Спочатку додаємо коментар
            cursor.execute("""
                INSERT INTO Comments (story_id, user_id, content) 
                VALUES (1, 1, 'Test comment for deletion')
            """)
            new_comment_id = cursor.lastrowid
            
            # Тепер видаляємо його
            cursor.execute("DELETE FROM Comments WHERE comment_id = %s", (new_comment_id,))
            
            # Перевіряємо, чи записалося в журнал
            cursor.execute("SELECT COUNT(*) FROM Comments_Deletion_Log WHERE comment_id = %s", (new_comment_id,))
            log_count = cursor.fetchone()[0]
            
            if log_count > 0:
                test_results.append({"test": "Comment deletion logging", "status": "PASSED"})
            else:
                test_results.append({"test": "Comment deletion logging", "status": "FAILED"})
            
            conn.rollback()  # Не зберігаємо зміни
        except Exception as e:
            test_results.append({"test": "Comment deletion logging", "status": f"Error: {str(e)[:50]}"})
            conn.rollback()
        
        return jsonify({
            "status": "success",
            "tests": test_results,
            "message": "Trigger tests completed"
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conn' in locals() and conn:
            conn.close()