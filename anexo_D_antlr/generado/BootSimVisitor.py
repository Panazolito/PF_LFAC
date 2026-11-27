# Generated from C:\Users\victo\OneDrive\Desktop\PF_LFAC\PF_1IL143\anexo_D_antlr\BootSim.g4 by ANTLR 4.9.3
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .BootSimParser import BootSimParser
else:
    from BootSimParser import BootSimParser

# This class defines a complete generic visitor for a parse tree produced by BootSimParser.

class BootSimVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by BootSimParser#programa.
    def visitPrograma(self, ctx:BootSimParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#SentenciaComando.
    def visitSentenciaComando(self, ctx:BootSimParser.SentenciaComandoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#SentenciaAsignar.
    def visitSentenciaAsignar(self, ctx:BootSimParser.SentenciaAsignarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#SentenciaSi.
    def visitSentenciaSi(self, ctx:BootSimParser.SentenciaSiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#SentenciaRepetir.
    def visitSentenciaRepetir(self, ctx:BootSimParser.SentenciaRepetirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#SentenciaBloque.
    def visitSentenciaBloque(self, ctx:BootSimParser.SentenciaBloqueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdSimple.
    def visitCmdSimple(self, ctx:BootSimParser.CmdSimpleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdConNumero.
    def visitCmdConNumero(self, ctx:BootSimParser.CmdConNumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdDisco.
    def visitCmdDisco(self, ctx:BootSimParser.CmdDiscoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdFirmware.
    def visitCmdFirmware(self, ctx:BootSimParser.CmdFirmwareContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdDispositivo.
    def visitCmdDispositivo(self, ctx:BootSimParser.CmdDispositivoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdGestor.
    def visitCmdGestor(self, ctx:BootSimParser.CmdGestorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#CmdKernel.
    def visitCmdKernel(self, ctx:BootSimParser.CmdKernelContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#esquema.
    def visitEsquema(self, ctx:BootSimParser.EsquemaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#firmware.
    def visitFirmware(self, ctx:BootSimParser.FirmwareContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#dispositivo.
    def visitDispositivo(self, ctx:BootSimParser.DispositivoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#expr.
    def visitExpr(self, ctx:BootSimParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprOrBin.
    def visitExprOrBin(self, ctx:BootSimParser.ExprOrBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprOrPaso.
    def visitExprOrPaso(self, ctx:BootSimParser.ExprOrPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprAndBin.
    def visitExprAndBin(self, ctx:BootSimParser.ExprAndBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprAndPaso.
    def visitExprAndPaso(self, ctx:BootSimParser.ExprAndPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprNotUn.
    def visitExprNotUn(self, ctx:BootSimParser.ExprNotUnContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprNotPaso.
    def visitExprNotPaso(self, ctx:BootSimParser.ExprNotPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprIgualPaso.
    def visitExprIgualPaso(self, ctx:BootSimParser.ExprIgualPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprIgualBin.
    def visitExprIgualBin(self, ctx:BootSimParser.ExprIgualBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprRelBin.
    def visitExprRelBin(self, ctx:BootSimParser.ExprRelBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprRelPaso.
    def visitExprRelPaso(self, ctx:BootSimParser.ExprRelPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprSumaBin.
    def visitExprSumaBin(self, ctx:BootSimParser.ExprSumaBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprSumaPaso.
    def visitExprSumaPaso(self, ctx:BootSimParser.ExprSumaPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprMultBin.
    def visitExprMultBin(self, ctx:BootSimParser.ExprMultBinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprMultPaso.
    def visitExprMultPaso(self, ctx:BootSimParser.ExprMultPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprMenosUnario.
    def visitExprMenosUnario(self, ctx:BootSimParser.ExprMenosUnarioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprUnariaPaso.
    def visitExprUnariaPaso(self, ctx:BootSimParser.ExprUnariaPasoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprGrupo.
    def visitExprGrupo(self, ctx:BootSimParser.ExprGrupoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprEntero.
    def visitExprEntero(self, ctx:BootSimParser.ExprEnteroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprCadena.
    def visitExprCadena(self, ctx:BootSimParser.ExprCadenaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprBooleano.
    def visitExprBooleano(self, ctx:BootSimParser.ExprBooleanoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by BootSimParser#ExprVariable.
    def visitExprVariable(self, ctx:BootSimParser.ExprVariableContext):
        return self.visitChildren(ctx)



del BootSimParser