// SAS.g4
grammar SAS;

program
    : statement* EOF
    ;

statement
    : libstmt
    | datastep
    | procstep
    | includestmt
    | otherstmt
    ;

libstmt
    : LIBNAME ID STRING ';'
    ;

datastep
    : DATA datasetName (~';')* ';' (databody)? RUN? ';'?
    ;

datasetName
    : ID ('.' ID)?
    ;

databody
    : (lineWithSemi)*
    ;

procstep
    : PROC ID (procOptions)? ';' (procBody)? RUN? ';'?
    ;

procOptions
    : (ID | '=' | NUMBER | STRING | '(' | ')' | ',' )+
    ;

procBody
    : (lineWithSemi)*
    ;

includestmt
    : PERCENT? INCLUDE STRING ';'
    ;

otherstmt
    : lineWithSemi
    ;

lineWithSemi
    : ~';'+ ';'
    ;

// Tokens
LIBNAME : [lL][iI][bB][nN][aA][mM][eE];
DATA    : [dD][aA][tT][aA];
PROC    : [pP][rR][oO][cC];
RUN     : [rR][uU][nN];
INCLUDE : [iI][nN][cC][lL][uU][dD][eE];
PERCENT : '%';
ID      : [a-zA-Z_][a-zA-Z0-9_$]* ;
NUMBER  : [0-9]+ ('.' [0-9]+)?;
STRING  : '\'' (~'\'' )* '\'' | '"' (~'"')* '"' ;
WS      : [ \t\r\n]+ -> skip ;
SEMICOLON : ';' ;
COMMENT : '/*' .*? '*/' -> skip ;
LINECOMMENT : '//' ~[\r\n]* -> skip ;
