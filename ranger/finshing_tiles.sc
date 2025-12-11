Program FishingTileGenerator;
type FishingTile = record
tile:word;
x,y,z:integer;
end;

var
i: integer;
fishingTiles : array of FishingTile;

const
fishingPoleType = $0DBF; // ??? ??????
radius = 6; //????????? ??????? ??????, ??? ??????? ???????
filePath = 'C:\UO\Stealth\Scripts\ranger\fishing'; //????, ?? ???????? ??????? ???? ? ???????

{$Include 'all.inc'}

function checkFishingPole : Cardinal;
begin
  result:=0;
  if dead then exit;
  if GetType(ObjAtLayer(LhandLayer)) <> fishingPoleType then begin
    disarm;
    findtype (fishingPoleType, ground);
    if finditem > 0 then begin
      result := finditem;
      Equip(LhandLayer,finditem);
      wait(1000);
      AddToSystemJournal('There are '+inttostr(CountGround(fishingPoleType)) + ' fishing poles left.');
    end else begin
      AddToSystemJournal('No fishing poles left.');
      SetPauseScriptOnDisconnectStatus(true);
      SetARStatus(false);
      disconnect;
    end;
  end else begin
    result := ObjAtLayer(LhandLayer);
  end;
end;

Procedure StackFishes;
begin
  if dead then exit;
  if Weight > 300 then begin;
    if Count($09CC) > 0 then stack($09CC,$0000);
    if Count($09CE) > 0 then stack($09CE,$0000);
    if Count($09CD) > 0 then stack($09CD,$0000);
    if Count($09CF) > 0 then stack($09CF,$0000);
  end;
end;

procedure addCoord(tile:word; x,y,z:integer);
var aLength:integer;
begin
  aLength := getArrayLength(fishingTiles);
  setArrayLength(fishingTiles, aLength + 1);
  fishingTiles[aLength].tile:=tile;
  fishingTiles[aLength].x:=x;
  fishingTiles[aLength].y:=y;
  fishingTiles[aLength].z:=z;
  Addtosystemjournal(IntToStr(tile) +' ' +IntToStr(x)+' ' +IntToStr(y) +' ' +IntToStr(z));
end;

procedure initCoord;
var
TileX, TileY, a,b,c : integer;
stime : TDateTime;
W0: Byte;
Tile0: TStaticCell;
begin
  hungry(1,ground);
  clearjournal;
  Addtosystemjournal('Initialization...');
  for TileX:= (GetX(self) - radius) to (GetX(self) + radius) do begin
    for TileY:= (GetY(self) - radius) to (GetY(self) + radius) do begin
      if checkFishingPole > 0 then begin
        StackFishes;
        if TargetPresent then CancelTarget;
        W0:=1;
        Tile0:=ReadStaticsXY(TileX,TileY,W0);
        if Tile0.StaticCount > 0 then begin
          {Addtosystemjournal(IntToStr(Tile0.Statics[0].Tile)+
          ' | X = ' +IntToStr(Tile0.Statics[0].X)+' | Y = ' +IntToStr(Tile0.Statics[0].Y)+' | Z = ' +IntToStr(Tile0.Statics[0].Z));}
          stime := Now;
          UseObject(ObjAtLayer(LHandLayer));
          WaitTargetTile(Tile0.Statics[0].Tile,Tile0.Statics[0].X,Tile0.Statics[0].Y,Tile0.Statics[0].Z);
          repeat
            wait(200);
            waitconnection(1000);
            a := InJournalBetweenTimes('performing|doing|t fish there|too far away|not in your line|seem to be|You find a message|an old tattered', stime, Now);
            b := InJournalBetweenTimes('not a fish!', stime, Now);
            c := InJournalBetweenTimes('a nice fish!', stime, Now);
            wait(200);
          until (a >= 0) or (b >= 0) or (c >= 0) or Dead or (Now > stime + (0.5/1440));
          if (b >= 0) then UOsay ('.guards');
          if (c >= 0) then addCoord(Tile0.Statics[0].Tile,Tile0.Statics[0].X,Tile0.Statics[0].Y,Tile0.Statics[0].Z);
          wait(1000);
        end else begin
          stime := Now;
          {Addtosystemjournal(IntToStr(0)+
          ' | X = ' +IntToStr(TileX)+' | Y = ' +IntToStr(TileY)+' | Z = ' +IntToStr(GetMapCell(TileX,TileY,W0).Z));}
          UseObject(ObjAtLayer(LHandLayer));
          WaitTargetTile(0,TileX,TileY,GetMapCell(TileX,TileY,W0).Z);
          repeat
            wait(200);
            waitconnection(1000);
            a := InJournalBetweenTimes('performing|doing|t fish there|too far away|not in your line|seem to be|You find a message|an old tattered', stime, Now);
            b := InJournalBetweenTimes('not a fish!', stime, Now);
            c := InJournalBetweenTimes('a nice fish!', stime, Now);
            wait(200);
          until (a >= 0) or (b >= 0) or (c >= 0) or Dead or (Now > stime + (0.5/1440));
          if (b >= 0) then UOsay ('.guards');
          if (c >= 0) then addCoord(0,TileX,TileY,GetMapCell(TileX,TileY,W0).Z);
          wait(1000);
        end;
      end else begin
        AddToSystemJournal('Something went wrong.');
        SetPauseScriptOnDisconnectStatus(true);
        SetARStatus(false);
        disconnect;
      end;
    end;
  end;
  Addtosystemjournal('Initialization complete! There are ' + inttostr(getArrayLength(fishingTiles)) + ' tiles.');
end;

procedure WriteCoordToFile();
var
List: TStringList;
begin
  List:= TStringList.Create;
  for i :=0 to getArrayLength(fishingTiles)-1 do begin
    List.Add(inttostr(fishingTiles[i].tile)+ ' ' + inttostr(fishingTiles[i].x) + ' ' + inttostr(fishingTiles[i].y)+ ' ' + inttostr(fishingTiles[i].z));
  end;
  List.SaveToFile(filePath+CharName()+'.txt');
  List.Free;
end;


begin
  SetARStatus(true);
  waitconnection(3000);
  checkdead;
  initCoord;
  WriteCoordToFile;
  SetARStatus(false);
  Disconnect;
end.