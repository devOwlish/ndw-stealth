Program EvaluatingIntelligence;
var t : Integer;
     enemy : Cardinal;

{$Include 'all.inc'}

Begin
  Enemy := $0082C208; {ИД объекта на чем качаем}
  SetARStatus(true);
  hungry(1,backpack);
  clearjournal;
  while not Dead do
    begin
      if Connected then
        begin
          for t := 0 to 10 do
            begin
              if TargetPresent then CancelTarget;
              CheckSave;
              NewMoveXY(GetX(enemy), GetY(enemy), True, 1, True);
              UseSkill('Evaluating Intelligence');
              WaitTargetObject(enemy);
              Wait(10000);
            end;
          Hungry(1,backpack);
      end;
  end;
End.