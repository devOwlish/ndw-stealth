program Stealth;

var
t: integer;

{$Include 'all.inc'}

begin
  SetARStatus(True);
  Hungry(1, -1);
  while not Dead do
  begin
    if connected then
    begin
      for t := 0 to 10 do
      begin
        while not hidden do
        begin
          UseSkill('Hiding');
          wait(11000);
        end;
        UseSkill('Stealth');
        wait(11000);
      end;
      Hungry(1, -1);
    end;
  end;
end.