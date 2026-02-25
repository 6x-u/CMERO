cimport CMeRo

from .Visitor cimport (
    CMeRoTransform, VisitorTransform, TreeVisitor,
    ScopeTrackingTransform, EnvTransform)

# Don't include mixins, only the main classes.
#cdef class SkipDeclarations:

cdef class NormalizeTree(CMeRoTransform):
    cdef bint is_in_statlist
    cdef bint is_in_expr
    cpdef visit_StatNode(self, node, is_listcontainer=*)

cdef class PostParse(ScopeTrackingTransform):
    cdef dict specialattribute_handlers
    cdef size_t lambda_counter
    cdef size_t genexpr_counter
    cdef bint in_pattern_node
    cdef _visit_assignment_node(self, node, list expr_list)


#class PxdPostParse(CMeRoTransform, SkipDeclarations):
#class InterpretCompilerDirectives(CMeRoTransform, SkipDeclarations):
#class WithTransform(VisitorTransform, SkipDeclarations):
#class DecoratorTransform(CMeRoTransform, SkipDeclarations):

#class AnalyseDeclarationsTransform(EnvTransform):

cdef class AnalyseExpressionsTransform(CMeRoTransform):
    cdef list positions

cdef class ExpandInplaceOperators(EnvTransform):
    pass

cdef class AlignFunctionDefinitions(CMeRoTransform):
    cdef dict directives
    cdef set imported_names
    cdef object scope

@CMeRo.final
cdef class YieldNodeCollector(TreeVisitor):
    cdef public list yields
    cdef public list returns
    cdef public list finallys
    cdef public list excepts
    cdef public bint has_return_value
    cdef public bint has_yield
    cdef public bint has_await
    cdef list excludes

@CMeRo.final
cdef class MarkClosureVisitor(CMeRoTransform):
    cdef bint needs_closure
    cdef list excludes

@CMeRo.final
cdef class CreateClosureClasses(CMeRoTransform):
    cdef list path
    cdef bint in_lambda
    cdef module_scope
    cdef generator_class

    cdef create_class_from_scope(self, node, target_module_scope, inner_node=*)
    cdef find_entries_used_in_closures(self, node)

#cdef class InjectGilHandling(VisitorTransform, SkipDeclarations):
#    cdef bint nogil

cdef class GilCheck(VisitorTransform):
    cdef list env_stack
    cdef int nogil_state
    cdef int nogil_state_at_current_gilstatnode
    cdef object in_lock_block

cdef class TransformBuiltinMethods(EnvTransform):
    cdef dict def_node_body_insertions
    cdef visit_CMERO_attribute(self, node)
