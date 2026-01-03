from django.db import models

class MuscleLog(models.Model):
    # 種目名（例：ベンチプレス）
    name = models.CharField(max_length=100)
    # 重量（kg）
    weight = models.FloatField()
    # 回数（reps）
    reps = models.IntegerField()
    # 日付（自動で今の時間を記録）
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.weight}kg x {self.reps}"