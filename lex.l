%{
    #include<stdio.h>
}%

%%

int|float|if|switch     {printf("KEYWORD %s\n",yytext);}
[0-9]+"."[0-9]+         {printf("Float %s\n",yytext);}
[0-9]+                  {printf("Intiger %s\n",yytext);}
[a-zA-Z_][a-zA-Z0-9]*   {printf("Identifier %s\n",yytext);}
[+-/\*]                 {printf("operator %s\n",yytext);}
.                       {printf("Invalid token");}

%%
int yywrap(){
    return 1;
}

int main(){
    printf("Enter input\n");
    yylex();
    return 0;
}